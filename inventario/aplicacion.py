"""Punto de entrada del inventario refactorizado."""
from datos_demo import conectar_db
from .repositorio import RepositorioProductos
from .servicio import obtener_inventario

def consultar_inventario(conexion=None):
    repositorio = RepositorioProductos(conexion if conexion is not None else conectar_db())
    return obtener_inventario(repositorio)
