# Definición de la clase Producto
class Producto:
    def __init__(self, id_prod, nombre, cantidad, precio):
        self.id_prod = id_prod
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id_prod} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"

    def a_linea_texto(self):
        """Prepara el formato para guardar en el archivo .txt"""
        return f"{self.id_prod},{self.nombre},{self.cantidad},{self.precio}\n"