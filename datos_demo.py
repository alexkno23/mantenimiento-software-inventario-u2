"""Adaptador didáctico SQLite para hacer ejecutable el fragmento del anexo.
Este archivo NO estaba incluido en el anexo; reproduce la interfaz conectar_db/query.
"""
import sqlite3
from contextlib import closing
from pathlib import Path

RUTA_BD = Path(__file__).resolve().parent / "inventario_demo.sqlite3"

class ConexionInventario:
    def __init__(self, ruta=RUTA_BD):
        self.ruta = str(ruta)

    def query(self, sql):
        with closing(sqlite3.connect(self.ruta)) as conexion:
            conexion.row_factory = sqlite3.Row
            cursor = conexion.execute(sql)
            return [dict(fila) for fila in cursor.fetchall()]

def conectar_db(ruta=RUTA_BD):
    return ConexionInventario(ruta)

def crear_datos_demo(ruta=RUTA_BD, cantidad=1200):
    """Base de datos determinista con columnas extra para comparar SELECT *."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(ruta)) as conexion:
        conexion.execute("DROP TABLE IF EXISTS productos")
        conexion.execute("""CREATE TABLE productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            categoria TEXT NOT NULL,
            proveedor TEXT NOT NULL,
            descripcion TEXT NOT NULL
        )""")
        conexion.executemany(
            "INSERT INTO productos (id,nombre,cantidad,categoria,proveedor,descripcion) VALUES (?,?,?,?,?,?)",
            ((n, f"Producto {n:05d}", n % 12, f"Categoria {n%7}",
              f"Proveedor {n%13}", (f"Descripcion del producto {n}. " * 14))
             for n in range(1,cantidad+1))
        )
        conexion.commit()
    return ruta
