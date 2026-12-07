"""Reglas y transformación de inventario desacopladas de la base de datos."""

def clasificar_stock(cantidad):
    """Conserva la regla original: menos de cinco unidades = bajo stock."""
    return "Bajo stock" if cantidad < 5 else "OK"

def transformar_producto(producto):
    """Mantiene exactamente el contrato de salida de Inventario V1."""
    return {
        "id": producto["id"],
        "nombre": producto["nombre"],
        "cantidad": producto["cantidad"],
        "estado": clasificar_stock(producto["cantidad"]),
    }

def obtener_inventario(repositorio):
    """Orquesta la transformación sin conocer SQLite ni instrucciones SQL."""
    return [transformar_producto(d) for d in repositorio.listar_productos()]
