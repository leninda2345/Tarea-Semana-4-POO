
# ==========================================
# CLASE CLIENTE
# Sistema de Gestion de Restaurante
# ==========================================

class Cliente:

    # Constructor de la clase
    def __init__(self, nombre, identificacion, telefono):
        self.nombre = nombre
        self.identificacion = identificacion
        self.telefono = telefono

    # Metodo para mostrar la informacion del cliente
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Identificacion:", self.identificacion)
        print("Telefono:", self.telefono)

    # Metodo especial para representar el cliente como texto
    def __str__(self):
        return f"{self.nombre} - ID: {self.identificacion}"
