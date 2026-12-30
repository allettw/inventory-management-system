# Inventory Management System

## Documento de contexto técnico y estado del proyecto

**Versión:** 1.1  
**Fecha de actualización:** 30 de diciembre de 2026  
**Lenguaje de programación:** Python  
**Estado:** Semana 1 cerrada — prototipo de consola; inicio de Semana 2  
**Repositorio:** `allettw/inventory-management-system`

---

# 1. Objetivo y alcance del sistema

## 1.1 Objetivo general

Desarrollar un sistema de gestión de inventario para un pequeño negocio dedicado a la comercialización de bolsas de basura y productos de limpieza.

El sistema busca centralizar la administración de productos, existencias, precios, costos y ventas, proporcionando herramientas para controlar las operaciones comerciales y generar información útil para la toma de decisiones.

El proyecto se desarrolla progresivamente en Python, comenzando con un prototipo de consola y evolucionando hacia una aplicación más completa, mantenible y profesional.

Además de satisfacer las necesidades del negocio, el proyecto tiene un objetivo académico y profesional: aplicar y fortalecer conocimientos de programación, programación orientada a objetos, arquitectura de software, gestión de datos, pruebas y desarrollo de interfaces.

## 1.2 Alcance funcional previsto

El sistema contempla las siguientes áreas:

1. **Gestión de productos:** registrar, consultar, modificar y eliminar productos.
2. **Gestión de inventario:** controlar existencias, registrar aumentos y actualizar automáticamente el stock después de las ventas.
3. **Gestión de precios:** administrar costos, precios de venta e impuestos.
4. **Gestión de ventas:** registrar ventas que puedan contener múltiples productos.
5. **Gestión de usuarios:** permitir que diferentes usuarios utilicen el sistema.
6. **Reportes:** consultar información sobre inventario, ventas, ingresos y productos.
7. **Almacenamiento de datos:** conservar la información entre ejecuciones.
8. **Interfaz gráfica:** evolucionar desde la interfaz de consola hacia una GUI.
9. **Integración con Excel:** utilizar archivos de Excel para almacenamiento, intercambio de información o generación de reportes, según se defina posteriormente.

Estas funcionalidades representan el alcance previsto. No significa que todas estén implementadas.

---

# 2. Requisitos del sistema

Se distinguen requisitos funcionales, que describen lo que el sistema debe hacer, y no funcionales, que establecen características de calidad y restricciones de diseño.

## 2.1 Requisitos funcionales

| ID    | Requisito                                       | Estado |
| ----- | ----------------------------------------------- | ------ |
| RF-01 | Registrar productos.                            | Implementado |
| RF-02 | Asignar códigos consecutivos automáticamente.   | Implementado en el prototipo |
| RF-03 | Consultar productos por código.                 | Implementado |
| RF-04 | Consultar productos por categoría.              | Implementado |
| RF-05 | Modificar información de productos.             | Parcialmente implementado: modificación de precio |
| RF-06 | Eliminar productos.                             | Implementado |
| RF-07 | Aumentar existencias manualmente.               | Implementado |
| RF-08 | Disminuir existencias mediante ventas.          | Implementado para ventas de un producto |
| RF-09 | Consultar productos con stock bajo.             | Implementado |
| RF-10 | Registrar ventas de múltiples productos.        | Pendiente |
| RF-11 | Calcular automáticamente el total de una venta. | Parcialmente implementado |
| RF-12 | Aplicar un impuesto fijo.                       | Pendiente |
| RF-13 | Mantener un historial de ventas.                | Implementado de manera básica en memoria |
| RF-14 | Generar reportes de inventario.                 | Parcialmente implementado |
| RF-15 | Generar reportes de ventas.                     | Parcialmente implementado |
| RF-16 | Permitir el uso por múltiples usuarios.         | Pendiente |
| RF-17 | Integrar almacenamiento persistente.            | Pendiente |
| RF-18 | Integrar funcionalidades de Excel.              | Pendiente |
| RF-19 | Incorporar una interfaz gráfica.                | Pendiente |

### Observaciones

- Los códigos de productos se generan consecutivamente en el prototipo; las reglas de no reutilización tras una eliminación deben seguir preservándose y verificándose.
- La modificación de productos está limitada principalmente a la actualización del precio.
- Las ventas actuales corresponden a un único producto por operación.
- Los reportes disponibles son cálculos básicos realizados sobre los datos en memoria.
- El sistema no conserva los datos después de cerrar el programa.

## 2.2 Requisitos no funcionales

Los siguientes requisitos se desprenden de los principios de desarrollo establecidos para el proyecto.

| ID     | Requisito                                                     | Estado |
| ------ | ------------------------------------------------------------- | ------ |
| RNF-01 | Mantener una arquitectura modular.                            | En desarrollo |
| RNF-02 | Separar la lógica de negocio de la interfaz.                  | Parcialmente aplicado; quedan responsabilidades de ventas en `main.py` |
| RNF-03 | Utilizar programación orientada a objetos cuando corresponda. | Implementado parcialmente |
| RNF-04 | Mantener código legible y seguir convenciones PEP 8.          | En desarrollo |
| RNF-05 | Validar las entradas del usuario.                             | Validaciones principales de productos auditadas; otras áreas pendientes |
| RNF-06 | Gestionar errores de manera apropiada.                        | Parcialmente implementado |
| RNF-07 | Evitar estados inconsistentes del inventario.                 | Verificado en operaciones de productos probadas; ventas múltiples pendientes |
| RNF-08 | Mantener la integridad de los datos.                          | Parcialmente verificado; falta persistencia y flujo transaccional de ventas múltiples |
| RNF-09 | Facilitar futuras ampliaciones del sistema.                   | En desarrollo |
| RNF-10 | Permitir pruebas independientes de la lógica de negocio.      | Las funciones de acciones se probaron de forma independiente; framework/suite permanente pendiente |
| RNF-11 | Conservar los datos de forma persistente.                     | Pendiente |
| RNF-12 | Mantener documentación técnica actualizada.                   | En actualización |

# 3. Decisiones técnicas y justificación

En esta sección se distinguen las decisiones confirmadas de las propuestas y los aspectos todavía pendientes.

## 3.1 Decisiones confirmadas

### Lenguaje de programación: Python

Se utiliza Python como lenguaje principal.

Razón: permite desarrollar el proyecto progresivamente y aplicar los conocimientos adquiridos durante la formación en Ingeniería en Computación.

### Programación orientada a objetos

El prototipo utiliza clases para representar las entidades principales del dominio.

Actualmente existen dos clases:

- `Producto`
- `Inventario`

La clase `Producto` representa un artículo comercializable y contiene sus atributos y operaciones.

La clase `Inventario` administra la colección de productos y las operaciones relacionadas con las ventas.

### Desarrollo incremental

El proyecto comienza con un prototipo de consola antes de desarrollar una interfaz gráfica.

Razón: primero se busca consolidar el funcionamiento de la lógica de negocio y posteriormente reutilizarla en otras interfaces.

### Separación de responsabilidades

Se ha acordado reorganizar el proyecto para separar:

- Datos de prueba.
- Interfaz de usuario.
- Acciones y lógica de aplicación.
- Entidades y lógica del dominio.

La interfaz de consola debe ser provisional y no determinar cómo funciona internamente el negocio.

### Funciones de negocio sin entradas ni salidas de consola

Se ha establecido como principio evitar `print()` e `input()` dentro de las funciones de lógica de negocio.

Las funciones deben recibir datos mediante parámetros y devolver resultados.

Esto facilita las pruebas y permite reutilizar la lógica desde una futura interfaz gráfica.

### Datos de prueba independientes

Los productos de ejemplo se trasladaron a `datos_prueba.py`, evitando mantenerlos directamente dentro de `main.py`.

### Capa de acciones

Se creó e integró `acciones.py` para recibir la instancia de `Inventario` y los datos capturados, validar y convertir entradas, coordinar las operaciones y devolver resultados que la interfaz pueda presentar.

Las funciones principales de gestión de productos reciben `inventario` como parámetro. No dependen de una instancia global.

## 3.2 Propuestas técnicas discutidas

### Base de datos SQLite

Se discutió una posible versión inicial del sistema utilizando SQLite.

La propuesta contemplaba almacenar productos, ventas y usuarios, evitando depender exclusivamente de estructuras en memoria.

También se discutieron transacciones para mantener la integridad de las operaciones de venta.

**Estado:** propuesta arquitectónica; no consta una decisión definitiva ni existe implementación en los archivos revisados.

### Arquitectura inicial propuesta

Se discutió una versión v0.1 con:

- Interfaz de consola.
- SQLite.
- Gestión de productos.
- Gestión de existencias.
- Ventas con múltiples productos.
- Usuarios y roles.
- Reportes.

Esta propuesta debe considerarse una dirección de desarrollo, no una arquitectura ya implementada.

## 3.3 Decisiones pendientes

| Tema                              | Situación                                                                            |
| --------------------------------- | ------------------------------------------------------------------------------------ |
| Base de datos definitiva          | SQLite fue propuesto; decisión final pendiente.                                      |
| Integración con Excel             | Forma de integración pendiente.                                                      |
| Framework de GUI                  | No seleccionado.                                                                     |
| Gestión de usuarios               | Requisitos generales aceptados; roles y permisos pendientes.                         |
| Generación de códigos             | El prototipo genera códigos consecutivos; revisar persistencia y no reutilización en futuras etapas. |
| Impuesto fijo                     | Falta definir tasa, base de cálculo y tratamiento del redondeo.                      |
| Estructura definitiva de ventas   | Pendiente diseñar ventas con múltiples productos.                                    |
| Persistencia del historial        | Pendiente definir almacenamiento y políticas de conservación.                        |
| Eliminación de productos vendidos | Se discutió desactivar productos en lugar de eliminarlos; falta formalizar la regla. |
| Pruebas automatizadas             | Framework y estrategia pendientes.                                                   |
| Empaquetado y distribución        | No definido.                                                                         |

---

# 4. Evolución de las decisiones y cambios

Durante el desarrollo se ha producido una evolución desde un prototipo concentrado en `main.py` hacia una estructura más modular.

## 4.1 Refactorización del prototipo

Se estableció el siguiente orden de trabajo:

1. Separar los datos de prueba en `datos_prueba.py`.
2. Organizar las funciones de interacción en `interfaz.py`.
3. Crear `acciones.py` para coordinar las operaciones entre la interfaz y el dominio.
4. Limpiar `main.py`.
5. Probar el funcionamiento después de la reorganización.

El propósito es que `main.py` se encargue principalmente del flujo general del programa.

## 4.2 Evolución de la interfaz

Inicialmente, el programa concentraba numerosas operaciones de entrada, salida y lógica en `main.py`.

Posteriormente se comenzaron a trasladar las funciones de presentación y captura de información a `interfaz.py`.

La dirección acordada es mantener la interfaz independiente de las reglas de negocio, de modo que posteriormente pueda sustituirse la consola por una GUI sin reescribir las operaciones principales.

## 4.3 Almacenamiento: Excel y SQLite

En el alcance general aparece la integración con Excel.

En una propuesta posterior se discutió SQLite como posible mecanismo de almacenamiento principal.

No hay evidencia suficiente para afirmar que Excel haya sido descartado o que SQLite haya sido seleccionado definitivamente.

Esta decisión debe permanecer abierta hasta evaluar las necesidades de almacenamiento, reportes e integración.

---

# 5. Funcionalidades implementadas

Esta sección describe lo que realmente se encuentra en los archivos revisados.

## 5.1 Clase `Producto`

Archivo: `clases.py`

Atributos:

- `codigo`
- `nombre`
- `categoria`
- `costo`
- `precio`
- `cantidad`

Métodos implementados:

| Método                  | Responsabilidad                                         |
| ----------------------- | ------------------------------------------------------- |
| `__init__()`            | Inicializar el producto.                                |
| `mostrar_informacion()` | Devolver los atributos del producto en un diccionario.  |
| `actualizar_precio()`   | Actualizar el precio si no es negativo.                 |
| `aumentar_stock()`      | Incrementar las existencias si la cantidad es positiva. |
| `disminuir_stock()`     | Reducir las existencias si hay suficiente stock.        |
| `calcular_utilidad()`   | Calcular la diferencia entre precio y costo.            |

La clase devuelve resultados y no utiliza instrucciones de consola para ejecutar estas operaciones.

## 5.2 Clase `Inventario`

Archivo: `clases.py`

Atributos:

- `productos`: lista de objetos `Producto`.
- `historial_ventas`: lista de diccionarios con información de ventas.

Métodos implementados:

| Método                        | Responsabilidad                                                     |
| ----------------------------- | ------------------------------------------------------------------- |
| `__init__()`                  | Inicializar las colecciones.                                        |
| `agregar_producto()`          | Incorporar productos evitando códigos duplicados.                   |
| `buscar_producto()`           | Buscar un producto por código.                                      |
| `eliminar_producto()`         | Eliminar un producto por código.                                    |
| `mostrar_productos()`         | Devolver información de los productos.                              |
| `buscar_por_categoria()`      | Filtrar productos por categoría.                                    |
| `mostrar_stock_bajo()`        | Obtener productos con existencias iguales o inferiores a un límite. |
| `calcular_valor_inventario()` | Calcular el valor del inventario utilizando costos.                 |
| `vender_producto()`           | Registrar una venta de un único producto y reducir sus existencias. |
| `mostrar_historial()`         | Devolver el historial de ventas.                                    |
| `calcular_ingresos_totales()` | Sumar los totales registrados en las ventas.                        |
| `producto_mayor_stock()`      | Obtener los productos con mayor cantidad de existencias.            |
| `producto_menor_stock()`      | Obtener los productos con menor cantidad de existencias.            |
| `producto_mayor_utilidad()`   | Obtener los productos con mayor utilidad unitaria.                  |
| `total_productos()`           | Devolver la cantidad de productos registrados.                      |

## 5.3 Datos de prueba

Archivo: `datos_prueba.py`

Se implementó:

`crear_inventario_prueba()`

La función crea un inventario y registra diez productos de ejemplo distribuidos entre las categorías:

- Bolsas.
- Limpieza.
- Accesorios.

Los productos tienen códigos manuales desde `001` hasta `010`.

La función devuelve el objeto `Inventario` creado.

Estos datos se utilizan como información inicial del prototipo y no constituyen almacenamiento persistente.

## 5.4 Interfaz de consola

Archivo: `interfaz.py`

Se encuentran implementadas funciones para:

- Mostrar el menú principal.
- Mostrar los submenús de búsqueda y reportes.
- Mostrar información de un producto.
- Mostrar listas de productos.
- Mostrar el historial de ventas.
- Solicitar datos para registrar productos y ventas.
- Solicitar datos para modificar precios y aumentar existencias.
- Solicitar criterios de búsqueda.
- Solicitar códigos para eliminación, confirmaciones y límites de stock bajo.

Las funciones de captura devuelven los datos solicitados; las conversiones y validaciones de las operaciones de productos se realizan en `acciones.py`.

## 5.5 Capa de acciones

Archivo: `acciones.py`

Se implementaron y probaron las siguientes funciones:

- `agregar_producto()`
- `modificar_precio()`
- `aumentar_stock()`
- `buscar_producto()`
- `eliminar_producto()`
- `consultar_inventario()`
- `consultar_stock_bajo()`

Estas funciones reciben la instancia de inventario cuando necesitan operar sobre ella, procesan los datos, aplican validaciones y devuelven diccionarios con el resultado de la operación.

Las siete funciones fueron auditadas durante la Semana 1. El desarrollador reportó 86 pruebas individuales satisfactorias en total.

## 5.6 Programa principal

Archivo: `main.py`

El archivo contiene el ciclo principal del programa y la gestión de las opciones del menú.

Actualmente incluye operaciones para:

- Registrar productos.
- Buscar productos por código o categoría.
- Modificar precios.
- Aumentar existencias.
- Eliminar productos.
- Consultar inventario y stock bajo.
- Registrar ventas de un producto por operación.
- Consultar historial.
- Generar reportes.

Las opciones del menú fueron probadas manualmente por el desarrollador y se reportó que funcionaron correctamente.

La separación de responsabilidades está aplicada en las operaciones principales de productos. Sin embargo, la opción de ventas todavía realiza conversiones y validaciones directamente en `main.py`, y algunas consultas de reportes llaman directamente a métodos de `Inventario`. Estos puntos pueden revisarse en etapas posteriores, sin ampliar innecesariamente el alcance de la Semana 1.

# 6. Problemas encontrados y soluciones aplicadas

## 6.1 Concentración de responsabilidades en `main.py`

**Problema:** el programa principal contiene lógica de negocio, captura de información, presentación y control del flujo.

**Solución acordada:** trasladar las funciones correspondientes a `interfaz.py` y `acciones.py`, manteniendo `main.py` como coordinador.

**Estado:** parcialmente resuelto. Las operaciones principales de productos se coordinan mediante `acciones.py`; la opción de ventas aún contiene validaciones y conversiones en `main.py`.

## 6.2 Datos de prueba dentro del programa principal

**Problema:** mantener los productos de ejemplo dentro de `main.py` dificulta su mantenimiento.

**Solución aplicada:** crear `datos_prueba.py` y trasladar allí la inicialización del inventario de prueba.

**Estado:** resuelto en los archivos disponibles.

## 6.3 Funciones de dominio acopladas a la consola

**Problema:** utilizar `print()` e `input()` en las operaciones del dominio dificulta reutilizarlas y probarlas.

**Solución aplicada:** los métodos de `Producto` e `Inventario` devuelven resultados en lugar de presentar directamente información en pantalla.

**Estado:** aplicado en los métodos revisados.

## 6.4 Validación de datos

Las entradas capturadas desde la consola requieren conversión y validación antes de ejecutar operaciones.

Durante la Semana 1 se concentraron en `acciones.py` las validaciones principales de registro, modificación de precio, aumento de stock, búsqueda, eliminación y consultas de inventario.

Se identificaron y corrigieron conversiones permisivas que aceptaban valores no deseados, como booleanos convertidos a números y valores `float` truncados mediante `int()` en las cantidades de stock y límites de consulta.

Las funciones auditadas rechazaron los casos inválidos probados y se comprobó que las operaciones inválidas seleccionadas no modificaran el inventario.

**Limitación pendiente:** la opción de ventas de `main.py` todavía contiene conversiones y validaciones propias. La estrategia de validación deberá completarse al rediseñar el flujo de ventas múltiples.

**Estado:** validaciones principales de gestión de productos auditadas; validación integral del sistema pendiente.

## 6.5 Repetición de datos durante errores de entrada

En `main.py` existe un comentario pendiente en el registro de productos: si el usuario introduce incorrectamente un valor numérico, actualmente puede tener que volver a introducir varios datos.

Se identificó la necesidad de mejorar la captura para conservar los valores válidos y solicitar nuevamente únicamente el dato incorrecto.

**Estado:** pendiente.

## 6.6 Operaciones de venta limitadas

El método `vender_producto()` actualmente procesa un único producto por operación.

La necesidad de registrar múltiples productos en una misma venta se discutió como requisito del sistema.

**Estado:** pendiente de diseño e implementación.

## 6.7 Persistencia de información

El inventario se crea mediante `crear_inventario_prueba()` y se mantiene en memoria.

No se identificó una base de datos ni un mecanismo de persistencia en los archivos revisados.

**Estado:** pendiente.

---

# 7. Estado actual del desarrollo

## 7.1 Estructura de archivos revisada

La estructura de trabajo del prototipo se encuentra dentro de `prototype/`:

```text
inventory-management-system/
└── prototype/
    ├── acciones.py
    ├── clases.py
    ├── datos_prueba.py
    ├── interfaz.py
    └── main.py
```

Esta estructura corresponde a los módulos del prototipo revisados durante la Semana 1. No representa necesariamente todos los archivos del repositorio.

## 7.2 Resumen por componente

| Componente | Estado |
|---|---|
| `Producto` | Implementado |
| `Inventario` | Implementado en versión básica |
| `datos_prueba.py` | Implementado |
| `interfaz.py` | Implementado para el flujo de consola actual |
| `acciones.py` | Implementado para las operaciones principales de productos e inventario |
| `main.py` | Menú de consola funcional; la venta conserva validaciones en el programa principal |
| Base de datos | No implementada |
| Integración Excel | No implementada |
| GUI | No implementada |
| Suite automatizada permanente | No establecida; se ejecutaron pruebas manuales y bloques de prueba |
| Documentación técnica central | En actualización |

## 7.3 Discrepancias entre README y código

El README declara funcionalidades como registro y gestión de productos, control de inventario, búsqueda, ventas, historial y reportes. Deben comunicarse sus límites actuales:

1. El registro de productos genera códigos consecutivos en el prototipo.
2. El control de inventario y las ventas operan sobre datos en memoria, sin persistencia.
3. La búsqueda por código y categoría está implementada.
4. Las ventas procesan un único producto por operación.
5. El historial existe en memoria y desaparece al cerrar el programa.
6. Los reportes disponibles son cálculos básicos.

El README deberá revisarse para describir estos límites con precisión y evitar sugerir que ya existen ventas múltiples, impuestos configurados o almacenamiento persistente.

## 7.4 Diagnóstico general

Al cierre de la Semana 1, el prototipo de consola cuenta con una capa de acciones para las operaciones principales de gestión de productos. Las siete funciones fueron auditadas y las pruebas individuales y de integración reportadas fueron satisfactorias.

La siguiente etapa se concentra en el flujo de ventas: pasar de ventas de un producto por operación a ventas con varios productos, definir el modelo de datos de la venta y garantizar que la validación, el registro y la actualización de existencias se realicen de forma coherente.

La persistencia, la GUI, Excel y la selección de tecnología de almacenamiento siguen pendientes. No deben describirse como implementadas.

# 8. Próximas tareas acordadas

## Semana 1 — Cerrada

Se completó la auditoría de las siete funciones principales de `acciones.py`, se ejecutaron pruebas de integración y se verificó manualmente el menú de consola, incluyendo ventas, historial y reportes.

El desarrollador confirmó que realizó los commits correspondientes a las correcciones de validación en `acciones.py` y a la eliminación de una importación no utilizada en `main.py`. No se registra un `push` como confirmado.

## Semana 2 — Ventas e integridad del inventario

**Objetivo:** completar el flujo de ventas y asegurar que las operaciones actualicen correctamente las existencias y los registros.

Trabajo previsto:

1. Revisar el modelo actual de ventas y el historial.
2. Definir cómo representar una venta que contiene varios productos.
3. Implementar el registro de múltiples productos dentro de una misma venta.
4. Validar códigos, cantidades y disponibilidad de existencias antes de confirmar la venta.
5. Evitar ventas con cantidades inválidas o superiores al stock disponible.
6. Actualizar las existencias después de una venta válida.
7. Calcular subtotales, impuestos fijos y total de la venta según las reglas del negocio.
8. Registrar la venta en el historial.
9. Probar ventas válidas, productos inexistentes, cantidades inválidas, stock insuficiente y ventas con varios productos.

### Criterio de cierre

Una venta con varios productos debe poder procesarse de forma coherente: validar todos los datos, calcular el total, registrar la operación y actualizar el inventario sin dejar estados parciales o inconsistentes.

### Primer paso recomendado

Inspeccionar en `clases.py` la implementación actual de `Inventario.vender_producto()` y `mostrar_historial()`, además de revisar cómo `main.py` construye y procesa los datos de venta. No asumir que el modelo actual ya soporta múltiples productos ni modificarlo antes de comprender su contrato.

## Pendientes posteriores

- Definir formalmente la tasa, base de cálculo y redondeo del impuesto fijo.
- Decidir el mecanismo de persistencia y su relación con la integración de Excel.
- Diseñar y desarrollar la GUI sin duplicar la lógica de negocio.
- Establecer una suite de pruebas automatizadas persistente.
- Revisar la separación de responsabilidades en la opción de ventas y los reportes.

# 9. Registro de decisiones y asuntos abiertos

Esta tabla sirve como referencia para evitar confundir propuestas con acuerdos definitivos.

| Tema                             | Clasificación        | Situación                                          |
| -------------------------------- | -------------------- | -------------------------------------------------- |
| Python                           | Confirmado           | Lenguaje principal.                                |
| Programación orientada a objetos | Confirmado           | Modelo actual basado en clases.                    |
| Prototipo de consola             | Confirmado           | Etapa inicial del desarrollo.                      |
| Separación de interfaz y dominio | Confirmado           | Principio arquitectónico.                          |
| `datos_prueba.py`                | Confirmado           | Separación de datos de prueba realizada.           |
| `acciones.py`                    | Confirmado           | Implementado para las operaciones principales de productos e inventario. |
| SQLite                           | Propuesto            | Falta decisión definitiva.                         |
| Excel                            | Requisito de alcance | Falta definir su función concreta.                 |
| Ventas múltiples                 | Requisito aceptado   | Falta implementación.                              |
| Impuesto fijo                    | Requisito aceptado   | Falta especificación detallada.                    |
| Usuarios múltiples               | Requisito aceptado   | Falta definir roles y permisos.                    |
| Códigos consecutivos             | Implementado         | El prototipo genera códigos consecutivos; mantener la regla de no reutilización. |
| GUI                              | Objetivo futuro      | Tecnología pendiente.                              |
| Persistencia                     | Objetivo futuro      | Mecanismo pendiente.                               |
| Pruebas automatizadas            | Pendiente            | Se ejecutaron bloques de prueba y pruebas manuales; falta una suite permanente. |

---

# 10. Principios que deben mantenerse durante el desarrollo

1. **Desarrollo incremental:** implementar y verificar cambios pequeños.
2. **Separación de responsabilidades:** evitar que la interfaz conozca los detalles internos de la lógica de negocio.
3. **Legibilidad:** preferir soluciones claras frente a abstracciones innecesarias.
4. **Reutilización:** mantener la lógica de negocio independiente de la interfaz.
5. **Validación:** comprobar los datos antes de modificar el inventario o registrar operaciones.
6. **Integridad:** evitar inconsistencias en existencias e historial de ventas.
7. **Mantenibilidad:** seguir convenciones de Python y utilizar nombres descriptivos.
8. **Pruebas:** no considerar funcionalidad terminada sin verificar su comportamiento.
9. **Documentación:** mantener actualizado el estado del proyecto y sus decisiones.
10. **Control de versiones:** utilizar Git y GitHub como fuente de verdad del código.

Los cambios deben preservar la funcionalidad existente, salvo que exista una razón técnica clara y se acuerde explícitamente modificarla.

---

# 11. Punto de reanudación oficial

**Estado al 30 de diciembre de 2026: Semana 1 cerrada; siguiente etapa, Semana 2 — Ventas e integridad del inventario.**

La Semana 1 completó la capa de acciones para gestión de productos e inventario. Se auditaron:

- `agregar_producto()`
- `modificar_precio()`
- `aumentar_stock()`
- `buscar_producto()`
- `eliminar_producto()`
- `consultar_inventario()`
- `consultar_stock_bajo()`

El desarrollador reportó 86 pruebas individuales satisfactorias, pruebas de integración del ciclo de vida de un producto, tres pruebas de integridad ante operaciones inválidas y pruebas manuales satisfactorias de las opciones del menú.

## Siguiente paso

Comenzar la Semana 2 inspeccionando el modelo actual de ventas:

1. Revisar `Inventario.vender_producto()` en `clases.py`.
2. Revisar `Inventario.mostrar_historial()` y la estructura actual de cada registro.
3. Revisar cómo `solicitar_datos_venta()` entrega los datos y cómo `main.py` los procesa.
4. Identificar qué partes pueden reutilizarse y qué cambios requiere una venta con múltiples productos.
5. Antes de implementar, definir el contrato de datos de una venta y las reglas para validar todos los productos y cantidades.

**Restricciones importantes:** no asumir que las ventas múltiples o los impuestos ya están implementados. No modificar el código antes de inspeccionar las implementaciones actuales. La venta debe validar todos sus componentes antes de modificar existencias o registrar el historial, para evitar estados parciales.

# 12. Consideraciones sobre este documento

Este documento representa el estado del proyecto al 30 de diciembre de 2026, según:

- El historial disponible de la conversación `inventory-management-system`.
- Los archivos de contexto y código compartidos durante el desarrollo, junto con las pruebas reportadas por el desarrollador.
- Los acuerdos y decisiones recuperados de conversaciones anteriores.

Las funcionalidades se clasifican según la evidencia disponible. Una propuesta no se considera una decisión definitiva y una funcionalidad discutida no se considera implementada sin evidencia en el código.

Cuando se incorporen cambios arquitectónicos, se implementen funcionalidades o se modifiquen decisiones, este documento deberá actualizarse.

**Objetivo de referencia:** desarrollar un sistema funcional, mantenible y profesional, comprendiendo y justificando las decisiones técnicas durante todo el proceso de construcción.
