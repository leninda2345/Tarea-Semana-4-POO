
# ==========================================
# CLASE RESTAURANTE
# Sistema de Gestion de Restaurante
# ==========================================

class Restaurante:

    # Constructor de la clase
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Metodo para agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)
        print("Producto agregado correctamente.")

    # Metodo para agregar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        print("Cliente registrado correctamente.")

    # Metodo para mostrar los productos
    def mostrar_productos(self):
        print("\n===== PRODUCTOS DEL RESTAURANTE =====")
        for producto in self.productos:
            print(producto)

    # Metodo para mostrar los clientes
    def mostrar_clientes(self):
        print("\n===== CLIENTES REGISTRADOS =====")
        for cliente in self.clientes:
            print(cliente)

    # Metodo para mostrar el nombre del restaurante
    def __str__(self):
        return f"Restaurante: {self.nombre}"
