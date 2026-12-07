"""Ejecuta el módulo legado con datos simulados, sin sistemas externos."""
from datos_demo import crear_datos_demo
from legado import obtener_inventario

if __name__ == "__main__":
    crear_datos_demo(cantidad=1200)
    filas = obtener_inventario()
    print("=== INVENTARIO V1 / LEGADO ===")
    print(f"Productos devueltos: {len(filas)}")
    for producto in filas[:6]:
        print(producto)
