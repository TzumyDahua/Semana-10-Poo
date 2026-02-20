import os
from producto import Producto  # Importamos la clase del otro archivo

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """Intenta cargar datos del archivo y maneja excepciones."""
        if not os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'w') as f:
                    pass
                print(f"Aviso: Archivo '{self.archivo}' no existía. Se ha creado uno nuevo.")
            except PermissionError:
                print("Error: No tienes permisos para crear el archivo en esta carpeta.")
            return

        try:
            with open(self.archivo, 'r') as f:
                for linea in f:
                    linea = linea.strip()
                    if linea:
                        id_p, nombre, cant, precio = linea.split(',')
                        self.productos.append(Producto(id_p, nombre, int(cant), float(precio)))
            print("Datos cargados correctamente desde el archivo.")
        except (FileNotFoundError, PermissionError) as e:
            print(f"Error crítico al acceder al archivo: {e}")
        except ValueError:
            print("Error: El archivo contiene datos corruptos o en formato incorrecto.")

    def guardar_en_archivo(self):
        """Sobrescribe el archivo con la información actualizada."""
        try:
            with open(self.archivo, 'w') as f:
                for p in self.productos:
                    f.write(p.a_linea_texto())
        except PermissionError:
            print("Error: No se pudo guardar debido a falta de permisos de escritura.")

    def agregar_producto(self, producto):
        if any(p.id_prod == producto.id_prod for p in self.productos):
            print("Error: El ID ya existe.")
            return
        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto guardado exitosamente.")

    def eliminar_producto(self, id_prod):
        inicial = len(self.productos)
        self.productos = [p for p in self.productos if p.id_prod != id_prod]
        if len(self.productos) < inicial:
            self.guardar_en_archivo()
            print("Producto eliminado correctamente.")
        else:
            print("ID no encontrado.")

    def actualizar_cantidad(self, id_prod, nueva_cant):
        for p in self.productos:
            if p.id_prod == id_prod:
                p.cantidad = nueva_cant
                self.guardar_en_archivo()
                print("Cantidad actualizada y guardada.")
                return
        print("ID no encontrado.")

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            for p in self.productos:
                print(p)