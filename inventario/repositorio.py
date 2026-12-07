"""Acceso a datos separado de la lógica de negocio."""

class RepositorioProductos:
    COLUMNAS = "id, nombre, cantidad"

    def __init__(self, conexion):
        self.conexion = conexion

    def listar_productos(self):
        return self.conexion.query(f"SELECT {self.COLUMNAS} FROM productos")
