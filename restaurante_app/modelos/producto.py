
class Producto:

    # Constructor de la clase
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Metodo para mostrar informacion
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Categoria:", self.categoria)
        print("Precio: $", self.precio)

    # Metodo especial
    def __str__(self):
        return f"{self.nombre} - {self.categoria} - ${self.precio:.2f}"
