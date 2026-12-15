# Importacion de las clases del proyecto.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creacion del objeto restaurante.
    mi_restaurante = Restaurante("Sabores del Ecuador")

    # Creacion de objetos producto.
    producto1 = Producto("Seco de pollo", "Comida", 3.50)
    producto2 = Producto("Encebollado", "Comida", 4.00)
    producto3 = Producto("Jugo natural", "Bebida", 1.50)

    # Creacion de objetos cliente.
    cliente1 = Cliente("Carlos Perez", "1001234567", "0991234567")
    cliente2 = Cliente("Maria Lopez", "1007654321", "0987654321")

    # Registro de productos en el restaurante.
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)

    # Registro de clientes en el restaurante.
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # Presentacion de la informacion.
    print("================================")
    print(" SISTEMA DE GESTION RESTAURANTE ")
    print("================================")
    print(mi_restaurante)

    # Mostrar los registros.
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()

    print("\nSistema ejecutado correctamente.")


if __name__ == "__main__":
    main()
