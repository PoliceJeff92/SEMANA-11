import sqlite3

class BaseDeDatos:
    """
    Clase para manejar la conexión y operaciones con la base de datos SQLite.
    Se encarga de las operaciones CRUD directamente en la tabla 'productos'.
    """
    def __init__(self, db_nombre="inventario.db"):
        # Establece la conexión con el archivo de la base de datos.
        # Si el archivo no existe, lo crea automáticamente.
        self.conn = sqlite3.connect(db_nombre)
        self.cursor = self.conn.cursor()
        self.crear_tabla()

    def crear_tabla(self):
        """Crea la tabla 'productos' si no existe, con ID, nombre, cantidad y precio."""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL
            )
        ''')
        self.conn.commit()

    def agregar_producto(self, producto):
        """Inserta un nuevo producto en la tabla 'productos'."""
        self.cursor.execute("INSERT INTO productos (id, nombre, cantidad, precio) VALUES (?, ?, ?, ?)",
                            (producto.id, producto.nombre, producto.cantidad, producto.precio))
        self.conn.commit()

    def obtener_productos(self):
        """Obtiene todos los productos de la tabla."""
        self.cursor.execute("SELECT id, nombre, cantidad, precio FROM productos")
        return self.cursor.fetchall()

    def eliminar_producto(self, id_producto):
        """Elimina un producto de la tabla por su ID único."""
        self.cursor.execute("DELETE FROM productos WHERE id=?", (id_producto,))
        self.conn.commit()

    def actualizar_producto(self, id_producto, nueva_cantidad, nuevo_precio):
        """Actualiza la cantidad y el precio de un producto existente."""
        self.cursor.execute("UPDATE productos SET cantidad=?, precio=? WHERE id=?",
                            (nueva_cantidad, nuevo_precio, id_producto))
        self.conn.commit()

    def cerrar_conexion(self):
        """Cierra la conexión con la base de datos."""
        self.conn.close()