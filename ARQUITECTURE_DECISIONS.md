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

## 6. Arquitectura y diseño del módulo de ventas

### 6.1 Modelo de ventas múltiples

Una venta representa una única transacción que puede contener uno o varios productos.

Se establece una estructura con dos niveles:

- **Venta:** contiene la información general de la transacción.
- **Detalle de venta:** contiene la información individual de cada producto vendido.

La información general de una venta incluye:

- `id_venta`
- `fecha_hora`
- `cliente`
- `productos`
- `subtotal`
- `impuesto`
- `total`

Cada detalle de venta conserva:

- `codigo`
- `nombre`
- `cantidad`
- `precio_unitario`
- `tasa_impuesto`
- `base_imponible`
- `impuesto`
- `total`

### 6.2 Instantánea histórica de productos

Cada detalle de venta almacenará una copia de los datos relevantes del producto en el momento de la transacción.

Se conservarán especialmente el nombre y el precio unitario para evitar que modificaciones o eliminaciones posteriores en el inventario alteren la información histórica de ventas.

El historial no dependerá de consultar los datos actuales del producto para representar una transacción pasada.

### 6.3 Identificadores de venta

Se utilizarán identificadores consecutivos con el formato `V001`, `V002`, `V003`, etc.

Reglas:

- El identificador será de tipo `str`.
- Tendrá el prefijo `V` seguido de un mínimo de tres dígitos.
- Los identificadores serán consecutivos y no se reutilizarán.
- El consecutivo avanzará únicamente cuando una venta se registre correctamente.
- El contador deberá conservarse o reconstruirse de manera segura al implementar persistencia.

### 6.4 Consolidación de productos repetidos

Cuando un mismo código de producto aparezca varias veces en una venta, las cantidades se consolidarán automáticamente en una única línea de detalle.

La disponibilidad del inventario se comprobará utilizando la cantidad total consolidada.

### 6.5 Atomicidad e integridad de las ventas

Una venta deberá registrarse completamente o no registrarse.

Antes de modificar el inventario se deberán validar todos los productos y sus cantidades.

El proceso deberá garantizar que:

- Todos los datos sean válidos.
- Todos los productos existan.
- Todos los productos tengan suficiente stock.
- No se realicen descuentos parciales de inventario.
- No se registren ventas incompletas en el historial.

La actualización del inventario y el registro de la venta deberán realizarse de manera consistente, evitando estados parciales ante errores durante la operación.

### 6.6 Responsabilidades de los módulos

Se establece la siguiente distribución de responsabilidades para el proceso de ventas:

- `interfaz.py`: captura los datos de la venta y presenta los resultados.
- `acciones.py`: convierte y valida los datos recibidos, coordina la operación y prepara la respuesta.
- `clases.py`: ejecuta las operaciones de dominio, comprueba las reglas de integridad y gestiona el inventario y el historial.
- `main.py`: coordina el flujo general de la aplicación y delega las operaciones en las capas correspondientes.

### 6.7 Contrato de la capa de acciones

Se establece la función:

`registrar_venta(inventario, datos_venta)`

La función recibirá la instancia de inventario y un diccionario con los datos capturados por la interfaz.

Su resultado tendrá una estructura consistente:

```python
{
    "exito": True,
    "mensaje": "Venta registrada correctamente.",
    "venta": venta
}
```

Cuando la operación falle:

```python
{
    "exito": False,
    "mensaje": "Descripción del error.",
    "venta": None
}
```

La capa de acciones será responsable de validar los datos de entrada y coordinar la operación, mientras que las clases del dominio garantizarán la integridad del inventario.

### 6.8 Precisión de los cálculos monetarios

Se utilizará `Decimal` de Python para los cálculos monetarios relacionados con las ventas, en lugar de `float`.

Las conversiones deberán realizarse desde representaciones decimales apropiadas, como cadenas de texto, evitando construir valores `Decimal` a partir de números `float` previamente aproximados.

La política de redondeo definitiva queda pendiente de confirmación con el comercio.

---

**Nota:** Las tasas tributarias, las excepciones por categoría y la metodología de cálculo de utilidad se documentan como reglas de negocio pendientes de confirmación, no como decisiones arquitectónicas definitivas.
