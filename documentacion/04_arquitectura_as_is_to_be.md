
# UNIDAD 2 — DIAGRAMAS DE ARQUITECTURA AS-IS Y TO-BE

## 1. Arquitectura AS-IS (antes de la intervención)

El módulo legado concentra varias responsabilidades en la función `obtener_inventario()`, incluyendo la consulta de productos, la clasificación de existencias y la construcción de resultados.

```mermaid
flowchart TD
    A["demo_legado.py"] --> B["legado.py"]
    B --> C["Consulta SQL: SELECT *"]
    B --> F["Clasificación de stock y construcción de resultados"]
    C --> D["datos_demo.py"]
    D --> E[("Base de datos SQLite")]
    F --> G["Lista de productos y estados"]
```

### Problemas identificados

- Responsabilidades concentradas en una sola función.
- Recuperación de columnas innecesarias.
- Acoplamiento entre consulta y reglas de negocio.
- Ausencia inicial de pruebas automatizadas.

## 2. Arquitectura TO-BE (después de la intervención)

La refactorización organiza las responsabilidades en componentes diferenciados para facilitar el mantenimiento y las pruebas.

```mermaid
flowchart TD
    A["Aplicación consumidora"] --> B["aplicacion.py: coordinación"]
    B --> C["repositorio.py: acceso a productos"]
    C --> D["datos_demo.py: conexión SQLite"]
    D --> E[("Base de datos SQLite")]
    B --> F["servicio.py: reglas de inventario"]
    F --> G["Productos clasificados"]
```

### Mejoras implementadas

- Separación entre acceso a datos y lógica de negocio.
- Consulta SQL con columnas específicas.
- Componentes organizados según sus responsabilidades.
- Pruebas automatizadas para verificar el comportamiento.
- Mejor facilidad de mantenimiento.

## 3. Comparación de arquitecturas

| Característica | AS-IS | TO-BE |
|---|---|---|
| Organización | Función concentrada | Componentes separados |
| Consulta SQL | SELECT * | Columnas necesarias |
| Reglas de negocio | Acopladas | Servicio independiente |
| Pruebas | Sin suite inicial | 10 pruebas satisfactorias |
| Mantenibilidad | Limitada | Mejorada |

## 4. Conclusión

La arquitectura TO-BE permite organizar el módulo en componentes diferenciados y facilita la incorporación de pruebas.

La intervención conserva los resultados funcionales verificados, mientras mejora la organización interna y el rendimiento observado.
