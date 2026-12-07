# UNIDAD 2 — SELECCIÓN Y JUSTIFICACIÓN DE LA TÉCNICA DE MANTENIMIENTO

## 1. Técnica seleccionada: Refactorización

Para intervenir el módulo legado Inventario V1 se seleccionó la técnica de refactorización, debido a que permite mejorar la estructura interna del código sin modificar su comportamiento funcional esperado.

El diagnóstico inicial identificó responsabilidades concentradas en una sola función, consultas SQL que recuperaban columnas innecesarias, ausencia de una capa de servicios independiente y falta de pruebas automatizadas.

Estas características dificultaban la mantenibilidad del sistema y justificaban una intervención técnica.

## 2. Justificación de la selección

La refactorización es adecuada para este caso porque el módulo original ya ejecutaba su función principal: recuperar productos y clasificarlos según su cantidad disponible.

Por lo tanto, no era necesario reemplazar completamente el sistema, sino mejorar su organización interna.

La intervención permitió:

- Separar el acceso a datos de la lógica de negocio.
- Establecer componentes con responsabilidades definidas.
- Optimizar las consultas SQL.
- Facilitar la implementación de pruebas automatizadas.
- Mantener los resultados funcionales comprobados.
- Reducir el acoplamiento y facilitar el mantenimiento futuro.

## 3. Técnicas alternativas no seleccionadas

### Ingeniería inversa

Esta técnica permite analizar un sistema existente para recuperar información sobre su estructura y funcionamiento.

Aunque resultaría útil para comprender el módulo legado, no fue seleccionada como técnica principal porque el propósito de la actividad era intervenir y mejorar directamente su código.

### Reingeniería

La reingeniería implica una transformación más amplia de un sistema, que puede involucrar cambios importantes en su arquitectura y procesos.

No se consideró necesaria porque el módulo podía mejorar mediante una reorganización controlada, sin desarrollar nuevamente toda la aplicación.

### Migración

La migración se utiliza para trasladar componentes, plataformas o datos hacia nuevos entornos tecnológicos.

No fue seleccionada porque no se identificó una necesidad de cambiar el lenguaje Python ni reemplazar la base de datos SQLite para resolver los problemas principales del ejercicio.

## 4. Resultados de la técnica aplicada

La intervención permitió establecer una arquitectura más modular y ejecutar diez pruebas automatizadas satisfactoriamente.

Las mediciones iniciales mostraron los siguientes resultados:

| Indicador | Antes | Después |
|---|---|---|
| Productos procesados | 1.200 | 1.200 |
| Tiempo mediano de ejecución | 8,626 ms | 2,220 ms |
| Reducción observada del tiempo | Referencia inicial | 74,26 % |
| Pruebas automatizadas | Sin suite inicial | 10 satisfactorias |
| Organización del código | Responsabilidades concentradas | Componentes separados |

Estos resultados corresponden al entorno local de simulación y no deben generalizarse automáticamente a producción.

## 5. Conclusión

La refactorización fue la técnica más adecuada porque permitió atender los problemas de mantenibilidad identificados sin modificar el propósito funcional del módulo.

La intervención produjo una estructura más organizada y verificable, acompañada de resultados favorables en las pruebas y mediciones realizadas.

Se concluye que la aplicación de técnicas de mantenimiento especializadas puede contribuir a reducir la deuda técnica y facilitar la evolución de sistemas existentes.
