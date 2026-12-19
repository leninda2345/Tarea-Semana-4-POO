
# ==========================================
# PROGRAMA PRINCIPAL
# Sistema de Gestion de Restaurante
# ==========================================

# Importacion de las clases
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear un objeto de la clase Restaurante
restaurante = Restaurante("Delicias del Sur")

print("===================================")
print("   SISTEMA DE GESTION DE RESTAURANTE")
print("===================================")
print(restaurante)


# Crear objetos de productos
producto1 = Producto("Hamburguesa", "Comida", 3.50)
producto2 = Producto("Pizza", "Comida", 5.00)
producto3 = Producto("Jugo Natural", "Bebida", 1.50)


# Crear objetos de clientes
cliente1 = Cliente("Carlos Perez", "1101234567", "0987654321")
cliente2 = Cliente("Maria Lopez", "1109876543", "0998765432")


# Registrar los productos en el restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)


# Registrar los clientes en el restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)


# Mostrar la informacion registrada
restaurante.mostrar_productos()
restaurante.mostrar_clientes()


print("\nSistema ejecutado correctamente.")
