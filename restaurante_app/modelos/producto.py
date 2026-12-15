# Clase que representa un producto del restaurante.

class Producto:

    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Muestra la informacion del producto.
    def __str__(self):
        return (
            f"Producto: {self.nombre} | "
            f"Categoria: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )
