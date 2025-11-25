import mysql.connector
from mysql.connector import Error

def conectar_bd():
    """Establece conexión con la base de datos"""
    try:
        conexion = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='gestioninventario'
        )
        return conexion
    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None

def mostrar_todos_proveedores():
    """Muestra todos los proveedores"""
    conexion = conectar_bd()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Proveedores")
        proveedores = cursor.fetchall()
        
        print("\n--- Listado Completo de Proveedores ---")
        for prov in proveedores:
            print(f"ID: {prov['codigo_proveedor']}")
            print(f"Nombre: {prov['nombre']}")
            print(f"NIT: {prov['nit']}")
            print(f"Dirección: {prov['direccion']}")
            print(f"Teléfono: {prov['telefono']}")
            print(f"Email: {prov['email']}")
            print(f"Estado: {prov['estado']}")
            print(f"Fecha Registro: {prov['fecha_registro']}")
            print("-----------------------------")
            
    except Error as e:
        print(f"Error al consultar proveedores: {e}")
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()
            
# Menú principal
def main():
    while True:
        print("\n--- MENÚ DE CONSULTA DE PROVEEDORES ---")
        print("1. Mostrar todos los proveedores")
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            mostrar_todos_proveedores()
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()