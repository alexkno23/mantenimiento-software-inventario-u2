# Unidad 2 | Inventario V1 — estado inicial (AS-IS)

Este proyecto transforma en un ejemplo **ejecutable** el fragmento de Python del
*Anexo U2 — Módulo legado para intervención técnica: Inventario V1* (2 páginas).

## Inicio

```powershell
python demo_legado.py
```

Usa exclusivamente Python estándar y una base de datos SQLite generada con
**productos ficticios**. La capa `datos_demo.py` se creó para poder ejecutar y
medir el código: **no fue entregada en el anexo**.

## Qué contiene el código del anexo

- `legado.py`: una sola función transforma registros y clasifica cantidad < 5.
- La consulta usa `SELECT *` y la función mezcla acceso a datos y formato.
- El anexo **reporta** duplicación en tres módulos y alta complejidad del
  sistema, pero no aporta esos archivos; no afirmaremos haberlos comprobado.

## Siguiente fase

Primero registra esta versión inicial con un commit en `main`. Después aplica
la intervención del segundo paquete en una rama `refactor/inventario-v1`.
No publiques resultados del segundo paquete antes del commit inicial.
