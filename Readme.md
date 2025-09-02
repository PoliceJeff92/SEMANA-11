Sistema de Gestión de Inventario - VerdeTech Quito
Descripción del Proyecto
Este proyecto es un sistema de gestión de inventario para una tienda de huertos urbanos inteligentes, como VerdeTech Quito. El sistema está diseñado para manejar eficientemente los productos (estructuras de cultivo, sensores, semillas, etc.) utilizando la Programación Orientada a Objetos (POO) y una base de datos SQLite para el almacenamiento persistente.

El programa se ejecuta a través de una interfaz de consola interactiva que permite a los usuarios realizar las siguientes operaciones:

Añadir nuevos productos.

Eliminar productos existentes.

Actualizar la cantidad y el precio de los productos.

Buscar productos por nombre.

Mostrar el inventario completo.

Estructura de Archivos
El proyecto está organizado en tres archivos principales para una mejor modularidad y claridad.

main.py: Es el punto de entrada del programa. Contiene la interfaz de usuario en la consola y el bucle principal del menú. Llama a las funcionalidades definidas en el archivo models.py.

models.py: Contiene las clases Producto e Inventario. La clase Inventario gestiona los productos en memoria utilizando un diccionario, lo que permite un acceso y manipulación de datos muy rápidos. Esta clase también se comunica con la base de datos a través de database.py.

database.py: Se encarga de toda la lógica de conexión y operaciones (CRUD) con la base de datos SQLite. Crea la base de datos inventario.db y la tabla productos si no existen.

Requisitos y Configuración
Para ejecutar este proyecto, solo necesitas tener Python 3 instalado en tu sistema. La librería sqlite3 viene incluida por defecto con Python, por lo que no es necesario instalar dependencias adicionales.

Cómo Usar el Sistema
Abre la terminal en la raíz de tu proyecto (la carpeta SEMANA 11).

Ejecuta el programa con el siguiente comando:

python main.py

El menú de opciones aparecerá en la consola. Sigue las instrucciones para añadir, actualizar o eliminar productos.

Nota: El archivo inventario.db se creará automáticamente en la misma carpeta cuando ejecutes el programa por primera vez.