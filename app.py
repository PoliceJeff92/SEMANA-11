from flask import Flask, render_template_string, request, redirect, url_for
from models import Inventario, Producto

# Inicialización de la aplicación Flask
app = Flask(__name__)

# Creación de una instancia de la clase Inventario.
# Esta instancia se encarga de gestionar los productos en memoria y en la base de datos.
inventario = Inventario()

# Bloque de código HTML para la interfaz de usuario.
# Se utiliza una cadena de texto multilínea para mantener todo el código en un solo lugar.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inventario VerdeTech Quito</title>
    <style>
        body { font-family: sans-serif; margin: 0; padding: 20px; background-color: #f4f4f9; color: #333; }
        .container { max-width: 900px; margin: auto; background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        h1, h2 { color: #2e7d32; text-align: center; }
        .product-list { margin-top: 20px; }
        .product { padding: 10px; border-bottom: 1px solid #ddd; display: flex; justify-content: space-between; align-items: center; }
        .product:last-child { border-bottom: none; }
        .product-details { flex-grow: 1; }
        .product-actions { display: flex; gap: 10px; }
        .form-add { margin-top: 20px; padding: 20px; background: #e8f5e9; border-radius: 8px; }
        .form-add input, .form-add button { padding: 8px; margin-right: 5px; border: 1px solid #ccc; border-radius: 4px; }
        button { background-color: #4CAF50; color: white; border: none; padding: 8px 12px; border-radius: 4px; cursor: pointer; }
        button:hover { background-color: #45a049; }
        .message { margin-top: 15px; text-align: center; color: #d32f2f; }
        .search-form { display: flex; justify-content: center; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌳 Inventario VerdeTech Quito 🌳</h1>
        <hr>
        <h2>Añadir Nuevo Producto</h2>
        <!-- Formulario para agregar un nuevo producto -->
        <form method="post" action="{{ url_for('anadir_producto') }}" class="form-add">
            <input type="number" name="id" placeholder="ID del Producto" required>
            <input type="text" name="nombre" placeholder="Nombre del Producto" required>
            <input type="number" name="cantidad" placeholder="Cantidad" required>
            <input type="number" step="0.01" name="precio" placeholder="Precio" required>
            <button type="submit">Añadir Producto</button>
        </form>

        <hr>
        <h2>Buscar Producto</h2>
        <!-- Formulario para buscar productos por nombre -->
        <form method="get" action="{{ url_for('buscar_producto') }}" class="search-form">
            <input type="text" name="nombre" placeholder="Buscar por nombre..." required>
            <button type="submit">Buscar</button>
        </form>

        <hr>
        <h2>Inventario Actual</h2>
        <div class="product-list">
            {% if message %}
            <p class="message">{{ message }}</p>
            {% endif %}
            <!-- Bucle para mostrar cada producto en el inventario -->
            {% for producto in productos %}
            <div class="product">
                <div class="product-details">
                    <strong>ID:</strong> {{ producto.id }} | <strong>Nombre:</strong> {{ producto.nombre }} | <strong>Cantidad:</strong> {{ producto.cantidad }} | <strong>Precio:</strong> ${{ "%.2f"|format(producto.precio) }}
                </div>
                <div class="product-actions">
                    <!-- Formulario para eliminar un producto -->
                    <form method="post" action="{{ url_for('eliminar_producto') }}" style="display:inline;">
                        <input type="hidden" name="id" value="{{ producto.id }}">
                        <button type="submit">Eliminar</button>
                    </form>
                    <!-- Formulario para actualizar un producto -->
                    <form method="post" action="{{ url_for('actualizar_producto') }}" style="display:inline;">
                        <input type="hidden" name="id" value="{{ producto.id }}">
                        Nueva Cantidad: <input type="number" name="cantidad" value="{{ producto.cantidad }}" style="width: 60px;">
                        Nuevo Precio: <input type="number" step="0.01" name="precio" value="{{ producto.precio }}" style="width: 60px;">
                        <button type="submit">Actualizar</button>
                    </form>
                </div>
            </div>
            {% else %}
            <p>📦 El inventario está vacío.</p>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

# Rutas de la aplicación web
# La función de cada ruta está documentada con comentarios y la lógica de la URL está definida por Flask.

@app.route('/')
def index():
    """Ruta principal ('/'). Muestra la lista completa de productos del inventario."""
    return render_template_string(HTML_TEMPLATE, productos=inventario.productos.values())

@app.route('/anadir_producto', methods=['POST'])
def anadir_producto():
    """Ruta para manejar el formulario de añadir producto. Solo acepta peticiones POST."""
    try:
        # Obtiene los datos del formulario y los convierte al tipo de dato correcto.
        id = int(request.form['id'])
        nombre = request.form['nombre']
        cantidad = int(request.form['cantidad'])
        precio = float(request.form['precio'])
        
        nuevo_producto = Producto(id, nombre, cantidad, precio)
        inventario.anadir_producto(nuevo_producto)
    except (ValueError, KeyError):
        # Ignora la solicitud si los datos del formulario son inválidos.
        pass
    # Redirige a la página principal después de la operación para mostrar el inventario actualizado.
    return redirect(url_for('index'))

@app.route('/eliminar_producto', methods=['POST'])
def eliminar_producto():
    """Ruta para manejar el formulario de eliminar producto. Solo acepta peticiones POST."""
    try:
        id = int(request.form['id'])
        inventario.eliminar_producto(id)
    except (ValueError, KeyError):
        pass
    return redirect(url_for('index'))

@app.route('/actualizar_producto', methods=['POST'])
def actualizar_producto():
    """Ruta para manejar el formulario de actualizar producto. Solo acepta peticiones POST."""
    try:
        id = int(request.form['id'])
        nueva_cantidad = int(request.form['cantidad'])
        nuevo_precio = float(request.form['precio'])
        inventario.actualizar_producto(id, nueva_cantidad, nuevo_precio)
    except (ValueError, KeyError):
        pass
    return redirect(url_for('index'))

@app.route('/buscar_producto', methods=['GET'])
def buscar_producto():
    """Ruta para buscar productos. Acepta peticiones GET a través de la URL."""
    nombre_buscado = request.args.get('nombre', '')
    if nombre_buscado:
        # Filtra los productos que contienen el nombre buscado (sin distinguir mayúsculas/minúsculas).
        encontrados = [p for p in inventario.productos.values() if nombre_buscado.lower() in p.nombre.lower()]
        
        # Si no se encuentra ningún producto, muestra un mensaje.
        if not encontrados:
            return render_template_string(HTML_TEMPLATE, productos=[], message=f"No se encontraron productos que contengan '{nombre_buscado}'.")
        # Si se encuentran productos, los muestra en la tabla.
        return render_template_string(HTML_TEMPLATE, productos=encontrados, message=f"Resultados de la búsqueda para '{nombre_buscado}'.")
    else:
        # Si el campo de búsqueda está vacío, redirige a la página principal.
        return redirect(url_for('index'))

if __name__ == '__main__':
    # Inicia el servidor de desarrollo de Flask.
    # El modo debug=True permite reiniciar el servidor automáticamente con cada cambio.
    app.run(debug=True)