"""Inventario V1: lógica del fragmento legado proporcionado en el anexo.
El adaptador SQLite para conectar_db está en datos_demo.py.
La función visible conserva la estructura del anexo.
"""
from datos_demo import conectar_db

def obtener_inventario():
    conexion = conectar_db()
    datos = conexion.query("SELECT * FROM productos")
    lista = []
    for d in datos:
        if d['cantidad'] < 5:
            alerta = "Bajo stock"
        else:
            alerta = "OK"
        lista.append({
            "id": d['id'],
            "nombre": d['nombre'],
            "cantidad": d['cantidad'],
            "estado": alerta
        })
    return lista
