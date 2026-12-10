# Architecture Decisions

## 1. Propósito

Este documento registra las decisiones arquitectónicas tomadas durante el desarrollo del Inventory Management System.

Su objetivo es mantener un historial de las decisiones técnicas relevantes, explicar sus fundamentos y establecer criterios para futuras implementaciones.

---

## 2. Gestión de la instancia de Inventario

### Decisión

Las funciones de `acciones.py` recibirán la instancia de `Inventario` como parámetro cuando necesiten realizar operaciones sobre ella.

Ejemplo conceptual:

```python
def modificar_precio(inventario, datos_precio):
    ...
```

No se utilizará una instancia global de `Inventario` dentro de `acciones.py`, ni este módulo será responsable de crearla.

### Justificación

Esta decisión busca reducir el acoplamiento entre módulos y facilitar la reutilización de la lógica de procesamiento.

Sus principales ventajas son:

- Evita depender de una instancia global específica.
- Permite trabajar con diferentes instancias de inventario.
- Facilita las pruebas unitarias.
- Hace explícitas las dependencias de las funciones.
- Permite reutilizar `acciones.py` desde diferentes interfaces.

### Integración con la futura interfaz gráfica

El proyecto contempla sustituir la interfaz de consola por una interfaz gráfica en una versión futura.

Al recibir `Inventario` como parámetro, las funciones de `acciones.py` podrán utilizarse desde ambas interfaces sin duplicar la lógica de procesamiento.

Por ejemplo:

- La interfaz de consola podrá llamar a `acciones.modificar_precio()`.
- La futura interfaz gráfica podrá llamar a esa misma función.

De esta manera, la lógica de procesamiento y las reglas de negocio no dependerán de la tecnología utilizada para presentar la información.

---

## 3. Responsabilidades de los módulos

Se establece la siguiente distribución:

| Módulo            | Responsabilidad                                                                         |
| ----------------- | --------------------------------------------------------------------------------------- |
| `main.py`         | Controlar el flujo principal de la aplicación y gestionar la instancia de inventario.   |
| `interfaz.py`     | Capturar datos y presentar información mediante la consola.                             |
| `acciones.py`     | Convertir datos, realizar validaciones, coordinar operaciones e interpretar resultados. |
| `clases.py`       | Contener las entidades y la lógica de negocio del inventario.                           |
| `datos_prueba.py` | Proporcionar datos para pruebas del prototipo.                                          |

---

## 4. Flujo general de comunicación

El flujo establecido para las operaciones es:

1. `main.py` identifica la operación solicitada.
2. `interfaz.py` captura los datos necesarios.
3. `acciones.py` recibe la instancia de inventario y los datos capturados.
4. `acciones.py` realiza las conversiones y validaciones correspondientes.
5. `clases.py` ejecuta la operación sobre el inventario.
6. `acciones.py` interpreta el resultado.
7. `interfaz.py` presenta la información al usuario.

---

## 5. Alcance de la decisión

Esta decisión se aplicará durante la refactorización del prototipo y se mantendrá como criterio arquitectónico para el desarrollo de la futura interfaz gráfica.

La incorporación de persistencia mediante Excel o una base de datos podrá requerir decisiones arquitectónicas adicionales. Estas se documentarán cuando corresponda.

**Estado:** Decisión acordada.
