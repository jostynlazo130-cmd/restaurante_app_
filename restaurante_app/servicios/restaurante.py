# Importacion de las clases Producto y Cliente.
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Registra un producto en el restaurante.
    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.productos.append(producto)
        else:
            raise TypeError("Se debe registrar un objeto de tipo Producto.")

    # Registra un cliente en el restaurante.
    def agregar_cliente(self, cliente):
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)
        else:
            raise TypeError("Se debe registrar un objeto de tipo Cliente.")

    # Muestra todos los productos registrados.
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Muestra todos los clientes registrados.
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)

    # Representa el restaurante como texto.
    def __str__(self):
        return f"Restaurante: {self.nombre}"
