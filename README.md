# Sistema Básico de Gestión de Restaurante

## Estudiante

Fernando Tutin

## Descripción

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO).

El sistema permite registrar productos disponibles en el restaurante y clientes registrados. Además, utiliza una clase de servicio para administrar la información y mostrarla en consola.

---

## 🏗️ Estructura del Proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

### Modelos

- Producto: representa los productos disponibles en el restaurante.
- Cliente: representa a los clientes registrados.

### Servicios

- Restaurante: administra productos y clientes mediante listas y métodos de gestión.

### Main

- Crea los objetos.
- Agrega los objetos al restaurante.
- Muestra la información registrada.

## Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos

## Reflexión

La modularización permite organizar mejor el código y separar responsabilidades. Gracias a esta estructura, cada archivo cumple una función específica, facilitando el mantenimiento, la comprensión y la reutilización del software. Además, las importaciones permiten que los módulos trabajen juntos de manera ordenada.