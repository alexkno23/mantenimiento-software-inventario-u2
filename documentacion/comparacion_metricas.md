# UNIDAD 2 — COMPARACIÓN DE MÉTRICAS ANTES Y DESPUÉS

## 1. Objetivo

Evaluar el impacto de la refactorización aplicada al módulo legado Inventario V1 mediante la comparación de indicadores de rendimiento, pruebas automatizadas y mantenibilidad.

## 2. Metodología

Se utilizó una base de datos SQLite simulada con 1.200 productos.

Para medir el rendimiento se realizaron quince ejecuciones de cada versión mediante la herramienta `timeit` de Python, utilizando la mediana como medida representativa.

Las pruebas se ejecutaron en un entorno local, conservando la misma cantidad de registros.

## 3. Tabla comparativa de resultados

| Indicador | Antes | Después |
|---|---|---|
| Productos procesados | 1.200 | 1.200 |
| Tiempo mediano de ejecución | 8,626 ms | 2,220 ms |
| Reducción del tiempo | Referencia inicial | 74,26 % |
| Pruebas automatizadas | Sin suite inicial | 10 satisfactorias |
| Consulta SQL | SELECT * | Columnas específicas |
| Estructura del código | Responsabilidades concentradas | Componentes separados |
| Separación de lógica de negocio | No independiente | Implementada |

## 4. Interpretación de resultados

La versión original registró un tiempo mediano de 8,626 milisegundos, mientras que la versión refactorizada alcanzó 2,220 milisegundos.

Esto representa una reducción aproximada del 74,26 % en el tiempo de ejecución observado.

La refactorización permitió separar el acceso a datos, la clasificación del inventario y la coordinación de operaciones.

También se optimizó la consulta SQL para recuperar únicamente las columnas necesarias.

Adicionalmente, se ejecutaron diez pruebas automatizadas, todas satisfactorias, lo que permitió comprobar los comportamientos funcionales incluidos en los casos evaluados.

## 5. Limitaciones

Los resultados corresponden a una simulación académica y pueden variar según las condiciones del computador.

Las pruebas satisfactorias no equivalen automáticamente a una cobertura del cien por ciento del código.

Tampoco se dispone todavía de mediciones comparativas de complejidad ciclomática ni de una muestra suficiente para generalizar el rendimiento a un entorno de producción.

## 6. Evidencias

- `04_rendimiento_antes.png`: medición inicial.
- `05_pruebas_automatizadas_ok.png`: diez pruebas superadas.
- `06_rendimiento_despues.png`: rendimiento posterior a la refactorización.

## 7. Conclusión

La intervención presentó una mejora favorable en el rendimiento observado y permitió establecer una arquitectura más modular y verificable.

Se recomienda ampliar las pruebas, incorporar mediciones continuas de rendimiento y evaluar el comportamiento del sistema con mayores volúmenes de datos antes de su implementación en producción.
