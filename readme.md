# Sistema de Gestión de Inventario y Auditoría (CLI)

Aplicación de línea de comandos (CLI) desarrollada en **Python** para gestionar el stock de productos con persistencia en archivo **JSON**, validación de datos de entrada, alertas de stock crítico y registro de auditoría de operaciones realizadas durante la sesión.

---

## Problema y objetivo

En entornos operativos o pequeños comercios, llevar el control de inventario en planillas sueltas o sin validaciones suele generar errores de formato, pérdida de cambios o falta de trazabilidad sobre qué se modificó.

El objetivo de este proyecto fue construir una herramienta modular en consola que permita:
- Administrar un catálogo de productos (alta, consulta, búsqueda, modificación por campo y baja) con guardado inmediato en disco.
- Prevenir errores de carga mediante validación de campos vacíos, normalización de texto y control de valores numéricos.
- Visualizar alertas de stock bajo (`<= 3` unidades) para facilitar la reposición.
- Mantener un registro de auditoría con fecha, hora, tipo de acción y detalle de cada movimiento efectuado en la ejecución actual.

---

## Herramientas y arquitectura

- **Lenguaje:** Python 3
- **Librerías y módulos:**
  - `rich` (`Console`, `Table`, `print`) para tablas, estilos, colores y alertas visuales en consola.
  - `json` y `os` para lectura, escritura y creación automática del archivo `stock.json`.
  - `datetime` para estampas de tiempo (`YYYY-MM-DD HH:MM:SS`) en el log de auditoría.
- **Estructura del proyecto:**
  - `main.py`: menú principal y bucle de ejecución con manejo de excepciones.
  - `inventario.py`: persistencia en `stock.json` y función de validación de entradas.
  - `funciones.py`: operaciones CRUD (`agregar`, `visualizar`, `buscar`, `modificar`, `eliminar`) y alertas de stock bajo.
  - `auditoria.py`: registro y visualización tabular del historial de cambios de la sesión.
  - `stock.json`: base de datos local de ejemplo con productos de *Almacén*, *Limpieza* y *Quiosco*.

---

## Resultados visuales
### Menú principal y listado de stock con alertas
![Menú principal y tabla de stock](stock.jpg)

### Modificación de producto y log de auditoría
![Auditoría de movimientos](Auditoria.jpg)

---

## Conclusiones

- **Separación de responsabilidades y mantenibilidad:** dividir la lógica en módulos (`main.py`, `inventario.py`, `funciones.py`, `auditoria.py`) facilita probar y ampliar funcionalidades sin tocar todo el código.
- **Calidad de datos desde el ingreso:** validar y tipar los datos antes de guardar reduce inconsistencias en el archivo JSON y mejora la confiabilidad de la información.
- **Trazabilidad y control operativo:** incorporar alertas de stock mínimo y un registro de auditoría refleja una mentalidad orientada al control y al seguimiento de cambios.