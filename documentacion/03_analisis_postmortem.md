# UNIDAD 2 — ANÁLISIS POSTMORTEM DE LA REFACTORIZACIÓN

## 1. Descripción general

Se realizó una intervención técnica sobre el módulo legado Inventario V1 mediante la técnica de refactorización, con el propósito de mejorar su estructura interna, optimizar el rendimiento y facilitar su mantenimiento.

La intervención se desarrolló en un entorno académico simulado, utilizando Python, SQLite, Visual Studio Code, Git y GitHub.

## 2. Elementos que funcionaron bien

La separación de responsabilidades permitió organizar el sistema en componentes independientes para el acceso a datos, la lógica de negocio y la coordinación de operaciones.

La optimización de la consulta SQL permitió recuperar únicamente las columnas necesarias para procesar el inventario.

Las diez pruebas automatizadas ejecutadas finalizaron satisfactoriamente, verificando los comportamientos incluidos en los casos evaluados.

Las mediciones realizadas mostraron una reducción del tiempo mediano de ejecución de 8,626 a 2,220 milisegundos, equivalente al 74,26 %.

El uso de Git permitió conservar la versión inicial y registrar por separado las modificaciones realizadas.

## 3. Dificultades encontradas

Durante el proceso fue necesario analizar un código legado que concentraba varias responsabilidades en una sola función.

Uno de los principales desafíos técnicos consistió en reorganizar la lógica sin alterar los resultados funcionales del sistema.

También se presentaron dificultades operativas durante la configuración inicial de Git, relacionadas con la identificación del usuario y la preparación del repositorio.

Estas situaciones se resolvieron mediante la configuración correspondiente y la verificación de los comandos ejecutados.

## 4. Riesgos que permanecen

Aunque los resultados obtenidos fueron favorables, todavía existen riesgos que deben considerarse:

- Las pruebas corresponden a un entorno simulado y no a un sistema de producción.
- Las mediciones de rendimiento pueden variar según la carga del computador.
- La base de datos utilizada contiene 1.200 registros, por lo que se requieren pruebas con mayores volúmenes de información.
- Las diez pruebas superadas no garantizan que todos los escenarios posibles estén cubiertos.
- No se ha comprobado directamente la duplicación de código reportada en otros tres módulos del sistema original.
- Se requiere ampliar la validación de errores, entradas inesperadas y condiciones de operación.

## 5. Recomendaciones técnicas

Se recomienda incorporar pruebas automatizadas en un proceso de integración continua.

También es conveniente implementar herramientas de análisis estático, medir la cobertura de pruebas y supervisar periódicamente el rendimiento del sistema.

Para futuras versiones se propone ampliar los escenarios de prueba, validar el comportamiento con bases de datos más grandes y fortalecer el manejo de excepciones.

Asimismo, se recomienda mantener actualizada la documentación técnica y utilizar ramas de desarrollo para registrar las modificaciones de manera controlada.

## 6. Reflexión personal

Esta actividad me permitió comprender que el mantenimiento de software no consiste únicamente en corregir errores visibles, sino también en mejorar la organización interna y prevenir futuros problemas.

Aprendí la importancia de analizar un sistema antes de modificarlo, seleccionar una técnica adecuada y comprobar los resultados mediante pruebas y métricas.

También comprendí que la trazabilidad mediante Git y GitHub facilita la identificación de los cambios y proporciona evidencias del proceso técnico.

Considero que la refactorización es una estrategia valiosa para prolongar la vida útil de los sistemas existentes, reducir la deuda técnica y facilitar su evolución.

## 7. Conclusión

La intervención permitió obtener una estructura más modular y una mejora significativa en el tiempo de ejecución observado.

Los resultados fueron respaldados por diez pruebas automatizadas satisfactorias y mediciones comparativas realizadas en el entorno local.

No obstante, antes de considerar el módulo preparado para producción, sería necesario ampliar las pruebas, evaluar los riesgos pendientes y verificar su comportamiento bajo condiciones de operación más exigentes.
