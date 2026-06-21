# Importación de clases

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear productos

producto1 = Producto(
    "Maito de Pescado",
    8.50,
    "Plato Principal"
)

producto2 = Producto(
    "Jugo de Naranja",
    2.00,
    "Bebida"
)

producto3 = Producto(
    "Helado",
    1.75,
    "Postre"
)

# Crear clientes

cliente1 = Cliente(
    "Fernando Tutin",
    "0991234567"
)

cliente2 = Cliente(
    "Genesis Estrella",
    "0987654321"
)

# Crear restaurante

restaurante = Restaurante()

# Agregar productos

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Agregar clientes

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información

print("=== PRODUCTOS DEL RESTAURANTE ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()