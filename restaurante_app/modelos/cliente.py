# Clase que representa a un cliente.

class Cliente:

    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    # Muestra los datos del cliente.
    def __str__(self):
        return (
            f"Nombre: {self.nombre} | "
            f"Cedula: {self.cedula} | "
            f"Telefono: {self.telefono}"
        )
