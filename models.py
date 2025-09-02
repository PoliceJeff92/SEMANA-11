import sqlite3
from database import BaseDeDatos

class Producto:
    """Clase que representa un producto del inventario de VerdeTech Quito."""
    def __init__(self, id, nombre, cantidad, precio):
        self._id = id
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    @property
    def id(self):
        """Método para obtener el ID del producto."""
        return self._id

    @property
    def nombre(self):
        """Método para obtener el nombre del producto."""
        return self._nombre

    @property
    def cantidad(self):
        """Método para obtener la cantidad del producto."""
        return self._cantidad

    @cantidad.setter
    def cantidad(self, valor):
        """Método para establecer la cantidad del producto, con validación."""
        if valor >= 0:
            self._cantidad = valor
        else:
            print("La cantidad no puede ser negativa.")

    @property
    def precio(self):
        """Método para obtener el precio del producto."""
        return self._precio

    @precio.setter
    def precio(self, valor):
        """Método para establecer el precio del producto, con validación."""
        if valor >= 0:
            self._precio = valor
        else:
            print("El precio no puede ser negativo.")

    def __str__(self):
        return f"ID: {self.id} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"


class Inventario:
    """Clase que gestiona el inventario, usando un diccionario y la base de datos."""
    def __init__(self):
        self.db = BaseDeDatos()
        # Usamos un diccionario para un acceso rápido a los productos por ID.
        self.productos = {}  
        self.cargar_inventario_desde_db()
        # Carga los productos iniciales si el inventario está vacío.
        if not self.productos:
            self.cargar_productos_iniciales()
            
    def cargar_inventario_desde_db(self):
        """Carga todos los productos desde la base de datos al diccionario en memoria."""
        datos = self.db.obtener_productos()
        for item in datos:
            id, nombre, cantidad, precio = item
            self.productos[id] = Producto(id, nombre, cantidad, precio)

    def cargar_productos_iniciales(self):
        """
        Precarga el inventario con productos de ejemplo de VerdeTech Quito.
        Esta función solo se ejecuta la primera vez que se crea el archivo de la base de datos.
        """
        productos_iniciales = [
            (101, "Kit de Huerto Básico", 50, 25.50),
            (102, "Kit de Semillas Orgánicas", 100, 8.75),
            (103, "Sensor de Humedad", 75, 15.00),
            (104, "Estructura de Cultivo Modular", 30, 75.00),
            (105, "Sistema de Riego Automático", 20, 120.00)
        ]
        
        for id, nombre, cantidad, precio in productos_iniciales:
            producto = Producto(id, nombre, cantidad, precio)
            self.anadir_producto(producto)
        print("\n✅ Inventario inicial de VerdeTech Quito cargado.")

    def anadir_producto(self, producto):
        """Añade un producto al inventario y a la base de datos."""
        if producto.id in self.productos:
            print(f"❌ Error: El producto con ID {producto.id} ya existe.")
        else:
            self.productos[producto.id] = producto
            self.db.agregar_producto(producto)
            print(f"✅ Producto '{producto.nombre}' añadido con éxito.")

    def eliminar_producto(self, id_producto):
        """Elimina un producto del inventario y de la base de datos."""
        if id_producto in self.productos:
            del self.productos[id_producto]
            self.db.eliminar_producto(id_producto)
            print(f"✅ Producto con ID {id_producto} eliminado con éxito.")
        else:
            print(f"❌ Error: No se encontró ningún producto con ID {id_producto}.")

    def actualizar_producto(self, id_producto, nueva_cantidad, nuevo_precio):
        """Actualiza la cantidad y el precio de un producto en el inventario y la base de datos."""
        if id_producto in self.productos:
            producto = self.productos[id_producto]
            producto.cantidad = nueva_cantidad
            producto.precio = nuevo_precio
            self.db.actualizar_producto(id_producto, nueva_cantidad, nuevo_precio)
            print(f"✅ Producto con ID {id_producto} actualizado con éxito.")
        else:
            print(f"❌ Error: No se encontró ningún producto con ID {id_producto}.")

    def buscar_producto_por_nombre(self, nombre):
        """Busca y muestra productos que contengan el nombre especificado."""
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if encontrados:
            print("\n🔍 Resultados de la búsqueda:")
            for p in encontrados:
                print(p)
        else:
            print(f"❌ No se encontraron productos que contengan '{nombre}'.")

    def mostrar_inventario(self):
        """Muestra todos los productos en el inventario."""
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            print("\n📦 Inventario de VerdeTech Quito:")
            # Se convierte el diccionario a una lista de productos para poder ordenarlos
            productos_ordenados = sorted(self.productos.values(), key=lambda p: p.id)
            for producto in productos_ordenados:
                print(producto)