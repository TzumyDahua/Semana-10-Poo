from inventario import Inventario
from producto import Producto

def mostrar_menu():
    print("\n--- GESTIÓN DE INVENTARIO (CON ARCHIVOS) ---")
    print("1. Agregar")
    print("2. Eliminar")
    print("3. Actualizar Cantidad")
    print("4. Mostrar Inventario")
    print("5. Salir")

def ejecutar():
    mi_inventario = Inventario()
    
    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ")

        if opcion == "1":
            try:
                id_p = input("ID: ")
                nom = input("Nombre: ")
                can = int(input("Cantidad: "))
                pre = float(input("Precio: "))
                mi_inventario.agregar_producto(Producto(id_p, nom, can, pre))
            except ValueError:
                print("Error: Cantidad y Precio deben ser números.")

        elif opcion == "2":
            id_p = input("ID del producto a eliminar: ")
            mi_inventario.eliminar_producto(id_p)

        elif opcion == "3":
            try:
                id_p = input("ID: ")
                can = int(input("Nueva cantidad: "))
                mi_inventario.actualizar_cantidad(id_p, can)
            except ValueError:
                print("Error: Ingrese un número válido.")

        elif opcion == "4":
            mi_inventario.mostrar_todos()

        elif opcion == "5":
            print("Cerrando sistema...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    ejecutar()