# Sistema de gestión de restaurante

Proyecto académico desarrollado en Python mediante Programación Orientada a Objetos (POO).

## Objetivo

Representar de manera básica la gestión de un restaurante, registrando productos y clientes. El proyecto demuestra el uso de clases, objetos, constructores, atributos, métodos, el método especial `__str__()` y organización modular mediante importaciones.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Descripción de los módulos

- **modelos/producto.py:** contiene la clase `Producto`, con nombre, categoría y precio. Su método `__str__()` presenta los datos del producto.
- **modelos/cliente.py:** contiene la clase `Cliente`, con nombre, cédula y teléfono. Su método `__str__()` presenta los datos del cliente.
- **servicios/restaurante.py:** contiene la clase `Restaurante`, que administra listas de productos y clientes. Incluye métodos para registrar y mostrar esos datos.
- **main.py:** crea los objetos, los registra en el restaurante y ejecuta los métodos para mostrar la información.

## Requisitos

- Python 3 instalado.
- No se necesitan librerías externas.

## Cómo ejecutar

1. Descargue o clone este repositorio.
2. Abra la carpeta `restaurante_app` en Visual Studio Code.
3. Abra una terminal en la carpeta principal del proyecto.
4. Ejecute:

```bash
python main.py
```

En algunos sistemas puede ser necesario utilizar `python3 main.py`.

## Funcionalidades demostradas

- Creación de objetos `Producto`, `Cliente` y `Restaurante`.
- Registro de productos y clientes.
- Visualización organizada de la información en consola.
- Importación de clases entre módulos.
- Uso de constructores `__init__()` y del método especial `__str__()`.

## Autor

Proyecto realizado como actividad de la Semana 4 de Programación Orientada a Objetos.
