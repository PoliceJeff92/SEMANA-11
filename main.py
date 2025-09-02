# Importamos las clases Inventario y Producto desde el archivo models.py
from models import Inventario, Producto
import sqlite3

def menu_principal():
    """Muestra el menú de opciones para el usuario."""
    print("\n🌳 Sistema de Gestión de Inventario VerdeTech Quito 🌳")
    print("-----------------------------------------------------")
    print("1. Añadir nuevo producto")
    print("2. Eliminar producto por ID")
    print("3. Actualizar cantidad/precio de un producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar todo el inventario")
    print("6. Salir")
    print("-----------------------------------------------------")

def main():
    """Función principal que inicia y ejecuta el programa."""
    try:
        # Creamos una instancia de la clase Inventario, que a su vez se conecta a la base de datos
        inventario = Inventario()
    except sqlite3.Error as e:
        print(f"❌ Error al conectar a la base de datos: {e}")
        return

    while True:
        menu_principal()
        opcion = input("➡️ Elige una opción: ")

        if opcion == '1':
            try:
                id_prod = int(input("  ID del producto: "))
                nombre = input("  Nombre del producto: ")
                cantidad = int(input("  Cantidad: "))
                precio = float(input("  Precio: "))
                nuevo_producto = Producto(id_prod, nombre, cantidad, precio)
                inventario.anadir_producto(nuevo_producto)
            except ValueError:
                print("❌ Entrada inválida. Asegúrate de ingresar números para ID, cantidad y precio.")
        
        elif opcion == '2':
            try:
                id_prod = int(input("  ID del producto a eliminar: "))
                inventario.eliminar_producto(id_prod)
            except ValueError:
                print("❌ Entrada inválida. Ingresa un número para el ID.")
        
        elif opcion == '3':
            try:
                id_prod = int(input("  ID del producto a actualizar: "))
                nueva_cantidad = int(input("  Nueva cantidad: "))
                nuevo_precio = float(input("  Nuevo precio: "))
                inventario.actualizar_producto(id_prod, nueva_cantidad, nuevo_precio)
            except ValueError:
                print("❌ Entrada inválida. Ingresa números para la cantidad y el precio.")

        elif opcion == '4':
            nombre = input("  Ingresa el nombre del producto a buscar: ")
            inventario.buscar_producto_por_nombre(nombre)

        elif opcion == '5':
            inventario.mostrar_inventario()

        elif opcion == '6':
            print("👋 Saliendo del programa. ¡Hasta pronto!")
            inventario.cerrar_db()
            break
            
        else:
            print("❌ Opción no válida. Por favor, elige una opción del 1 al 6.")

if __name__ == "__main__":
    main()