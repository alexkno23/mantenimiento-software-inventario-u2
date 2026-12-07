"""Regresiones y pruebas de la refactorización U2."""
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from datos_demo import ConexionInventario, crear_datos_demo
from legado import obtener_inventario as obtener_legado
from inventario.aplicacion import consultar_inventario
from inventario.repositorio import RepositorioProductos
from inventario.servicio import clasificar_stock, transformar_producto, obtener_inventario

class RepositorioFalso:
    def __init__(self, filas):
        self.filas = filas
    def listar_productos(self):
        return self.filas

class ConexionEspia:
    def __init__(self, datos):
        self.datos = datos
        self.consultas = []
    def query(self, sql):
        self.consultas.append(sql)
        return self.datos

class TestInventario(unittest.TestCase):
    def test_clasifica_cuatro_como_bajo_stock(self):
        self.assertEqual(clasificar_stock(4), "Bajo stock")

    def test_clasifica_cinco_como_ok(self):
        self.assertEqual(clasificar_stock(5), "OK")

    def test_clasifica_cero_como_bajo_stock(self):
        self.assertEqual(clasificar_stock(0), "Bajo stock")

    def test_transformacion_respeta_contrato_original(self):
        self.assertEqual(
            transformar_producto({"id": 1, "nombre": "Arroz", "cantidad": 4}),
            {"id": 1, "nombre": "Arroz", "cantidad": 4, "estado": "Bajo stock"}
        )

    def test_repositorio_vacio(self):
        self.assertEqual(obtener_inventario(RepositorioFalso([])), [])

    def test_se_conserva_orden_de_productos(self):
        entradas = [{"id": 3,"nombre": "A","cantidad": 9},
                    {"id": 1,"nombre": "B","cantidad": 2}]
        self.assertEqual([p["id"] for p in obtener_inventario(RepositorioFalso(entradas))], [3,1])

    def test_consulta_selecciona_solo_columnas_necesarias(self):
        espia = ConexionEspia([])
        RepositorioProductos(espia).listar_productos()
        self.assertEqual(espia.consultas, ["SELECT id, nombre, cantidad FROM productos"])
        self.assertNotIn("*", espia.consultas[0])

    def test_sin_columna_cantidad_se_preserva_el_error(self):
        with self.assertRaises(KeyError):
            transformar_producto({"id": 1, "nombre": "X"})

    def test_salida_igual_a_legado_con_registros_reales(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "test.sqlite3"
            crear_datos_demo(ruta, cantidad=200)
            with patch("legado.conectar_db", return_value=ConexionInventario(ruta)):
                esperado = obtener_legado()
            obtenido = consultar_inventario(ConexionInventario(ruta))
            self.assertEqual(esperado, obtenido)
            self.assertEqual(len(obtenido), 200)

    def test_repositorio_y_servicio_con_datos_simulados(self):
        datos = [{"id": 1,"nombre": "A","cantidad": 4},
                 {"id": 2,"nombre": "B","cantidad": 5},
                 {"id": 3,"nombre": "C","cantidad": 0}]
        espia = ConexionEspia(datos)
        resultado = consultar_inventario(espia)
        self.assertEqual([x["estado"] for x in resultado], ["Bajo stock","OK","Bajo stock"])

if __name__ == "__main__":
    unittest.main()
