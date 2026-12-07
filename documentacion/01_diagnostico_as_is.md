# Fase 1. Diagnóstico técnico AS-IS | Inventario V1

**Fuente:** Anexo U2, páginas 1 y 2. Caso académico simulado.

## Flujo original

`obtener_inventario()` → `conectar_db()` → `SELECT * FROM productos` → bucle
`for` → condición `cantidad < 5` → diccionarios con id, nombre, cantidad, estado.

## Problemas visibles en el fragmento

1. **Responsabilidades mezcladas:** consulta, clasificación y transformación
   están en la misma función (acoplamiento, difícil de probar aisladamente).
2. **Consulta amplia:** `SELECT *` recupera información adicional que no se usa
   para responder; en la simulación hay columnas de categoría, proveedor y descripción.
3. **Sin controles automatizados en el anexo:** no se suministra suite de pruebas.
4. **Dependencia externa:** la interfaz `conectar_db()` se menciona, pero la
   implementación no se entrega. Se agregó el adaptador didáctico `datos_demo.py`.

## Problemas reportados, NO verificados a partir del extracto

- Duplicación de lógica en otros tres módulos (no están anexos).
- Alta complejidad ciclomática del sistema completo (la función visible tiene
  un `for` y un `if`; no basta para demostrar por sí sola una complejidad elevada).

## Riesgos e impacto

- Mayor costo de modificación y de pruebas de regresión.
- Lectura de columnas innecesarias y posible sobrecarga en conjuntos grandes.
- Acoplamiento con acceso a datos.

## Límites del diagnóstico

No hay datos de producción ni pruebas de penetración; no se afirma que existan
inyecciones SQL o incidentes de seguridad reales. Las métricas posteriores son
mediciones de una simulación local, no del sistema institucional real.
