# Inventory Management System

## Documento de contexto técnico y estado del proyecto

**Versión:** 1.0  
**Fecha de actualización:** 9 de diciembre de 2026  
**Lenguaje de programación:** Python  
**Estado:** En desarrollo — prototipo de consola  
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

| ID    | Requisito                                       | Estado                        |
| ----- | ----------------------------------------------- | ----------------------------- |
| RF-01 | Registrar productos.                            | Parcialmente implementado     |
| RF-02 | Asignar códigos consecutivos automáticamente.   | Pendiente                     |
| RF-03 | Consultar productos por código.                 | Implementado                  |
| RF-04 | Consultar productos por categoría.              | Implementado                  |
| RF-05 | Modificar información de productos.             | Parcialmente implementado     |
| RF-06 | Eliminar productos.                             | Implementado                  |
| RF-07 | Aumentar existencias manualmente.               | Implementado                  |
| RF-08 | Disminuir existencias mediante ventas.          | Implementado                  |
| RF-09 | Consultar productos con stock bajo.             | Implementado                  |
| RF-10 | Registrar ventas de múltiples productos.        | Pendiente                     |
| RF-11 | Calcular automáticamente el total de una venta. | Parcialmente implementado     |
| RF-12 | Aplicar un impuesto fijo.                       | Pendiente                     |
| RF-13 | Mantener un historial de ventas.                | Implementado de manera básica |
| RF-14 | Generar reportes de inventario.                 | Parcialmente implementado     |
| RF-15 | Generar reportes de ventas.                     | Parcialmente implementado     |
| RF-16 | Permitir el uso por múltiples usuarios.         | Pendiente                     |
| RF-17 | Integrar almacenamiento persistente.            | Pendiente                     |
| RF-18 | Integrar funcionalidades de Excel.              | Pendiente                     |
| RF-19 | Incorporar una interfaz gráfica.                | Pendiente                     |

### Observaciones

- La modificación de productos está limitada principalmente a la actualización del precio en el prototipo.
- Las ventas actuales corresponden a un único producto por operación.
- Los reportes disponibles son cálculos básicos realizados sobre los datos en memoria.
- El sistema no conserva los datos después de cerrar el programa.

## 2.2 Requisitos no funcionales

Los siguientes requisitos se desprenden de los principios de desarrollo establecidos para el proyecto.

| ID     | Requisito                                                     | Estado                               |
| ------ | ------------------------------------------------------------- | ------------------------------------ |
| RNF-01 | Mantener una arquitectura modular.                            | En desarrollo                        |
| RNF-02 | Separar la lógica de negocio de la interfaz.                  | En desarrollo                        |
| RNF-03 | Utilizar programación orientada a objetos cuando corresponda. | Implementado parcialmente            |
| RNF-04 | Mantener código legible y seguir convenciones PEP 8.          | En desarrollo                        |
| RNF-05 | Validar las entradas del usuario.                             | Parcialmente implementado            |
| RNF-06 | Gestionar errores de manera apropiada.                        | Parcialmente implementado            |
| RNF-07 | Evitar estados inconsistentes del inventario.                 | Parcialmente implementado            |
| RNF-08 | Mantener la integridad de los datos.                          | Pendiente de implementar y verificar |
| RNF-09 | Facilitar futuras ampliaciones del sistema.                   | En desarrollo                        |
| RNF-10 | Permitir pruebas independientes de la lógica de negocio.      | Pendiente de establecer              |
| RNF-11 | Conservar los datos de forma persistente.                     | Pendiente                            |
| RNF-12 | Mantener documentación técnica actualizada.                   | En desarrollo                        |

---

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
| Generación de códigos             | Se desea automatizar, pero falta definir el mecanismo.                               |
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
- Mostrar el submenú de búsqueda.
- Mostrar el submenú de reportes.
- Mostrar información de un producto.
- Mostrar listas de productos.
- Mostrar el historial de ventas.
- Solicitar datos para registrar productos.
- Solicitar datos para ventas.
- Solicitar criterios de búsqueda.
- Solicitar información para modificar precios.

Las funciones de captura devuelven diccionarios con los datos ingresados.

También se ha comenzado a estructurar la separación entre captura de información y procesamiento de operaciones.

## 5.5 Programa principal

Archivo: `main.py`

El archivo contiene el ciclo principal del programa y la gestión de las opciones del menú.

Actualmente incluye operaciones para:

- Registrar productos.
- Buscar productos por código o categoría.
- Modificar precios.
- Aumentar existencias.
- Eliminar productos.
- Consultar productos.
- Consultar stock bajo.
- Registrar ventas.
- Consultar historial.
- Generar reportes.
- Salir del programa.

Sin embargo, el archivo todavía concentra buena parte de la lógica de aplicación y de las interacciones con el usuario.

La refactorización hacia `acciones.py` no está completada.

---

# 6. Problemas encontrados y soluciones aplicadas

## 6.1 Concentración de responsabilidades en `main.py`

**Problema:** el programa principal contiene lógica de negocio, captura de información, presentación y control del flujo.

**Solución acordada:** trasladar las funciones correspondientes a `interfaz.py` y `acciones.py`, manteniendo `main.py` como coordinador.

**Estado:** parcialmente resuelto.

## 6.2 Datos de prueba dentro del programa principal

**Problema:** mantener los productos de ejemplo dentro de `main.py` dificulta su mantenimiento.

**Solución aplicada:** crear `datos_prueba.py` y trasladar allí la inicialización del inventario de prueba.

**Estado:** resuelto en los archivos disponibles.

## 6.3 Funciones de dominio acopladas a la consola

**Problema:** utilizar `print()` e `input()` en las operaciones del dominio dificulta reutilizarlas y probarlas.

**Solución aplicada:** los métodos de `Producto` e `Inventario` devuelven resultados en lugar de presentar directamente información en pantalla.

**Estado:** aplicado en los métodos revisados.

## 6.4 Validación de datos

**Problema:** las entradas del usuario se reciben inicialmente como cadenas y deben convertirse a los tipos correspondientes.

En el prototipo ya existen algunas conversiones y validaciones en `main.py`.

Por ejemplo, el registro de productos verifica que costo, precio y cantidad no sean negativos.

También existen validaciones para cantidades enteras en operaciones de stock y ventas.

**Limitación identificada:** las validaciones están distribuidas en diferentes partes del programa y no existe todavía una estrategia centralizada.

**Próxima dirección:** trasladar el procesamiento y validación correspondiente a `acciones.py`.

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

Los archivos disponibles en el Proyecto son:

```text
Inventory Management System/
│
├── README.md
├── clases.py
├── datos_prueba.py
├── interfaz.py
└── main.py
```

La estructura anterior representa los archivos revisados en el Proyecto, no necesariamente el árbol completo del repositorio de GitHub.

En el historial se identificó una carpeta `prototype/` que contiene los módulos del prototipo. La ubicación exacta de los archivos subidos actualmente respecto al repositorio debe verificarse antes de realizar cambios.

## 7.2 Resumen por componente

| Componente                    | Estado                                                       |
| ----------------------------- | ------------------------------------------------------------ |
| `Producto`                    | Implementado                                                 |
| `Inventario`                  | Implementado en versión básica                               |
| `datos_prueba.py`             | Implementado                                                 |
| `interfaz.py`                 | Parcialmente implementado                                    |
| `acciones.py`                 | No implementado en los archivos revisados                    |
| `main.py`                     | Funcionalidad de consola presente; refactorización pendiente |
| Base de datos                 | No implementada                                              |
| Integración Excel             | No implementada                                              |
| GUI                           | No implementada                                              |
| Pruebas automatizadas         | No identificadas                                             |
| Documentación técnica central | Pendiente de establecer                                      |

## 7.3 Discrepancias entre README y código

El README actual declara como funcionalidades disponibles:

- Registro y gestión de productos.
- Control de inventario.
- Búsqueda por código y categoría.
- Registro de ventas.
- Historial de ventas.
- Reportes básicos.

Estas declaraciones representan el alcance anunciado, pero deben interpretarse con cuidado:

1. El registro de productos existe, aunque los códigos todavía se introducen manualmente.
2. El control de inventario existe, pero no tiene persistencia.
3. La búsqueda por código y categoría está implementada.
4. Las ventas existen, pero son individuales por producto.
5. El historial existe en memoria, pero desaparece al cerrar el programa.
6. Los reportes existen como cálculos básicos.

Por tanto, el README debería actualizarse cuando se consolide el estado funcional, para no dar a entender que el sistema tiene características que todavía no posee.

## 7.4 Diagnóstico general

El proyecto se encuentra en una etapa de transición entre un prototipo funcional de consola y una aplicación organizada por responsabilidades.

La lógica básica de productos e inventario ya existe.

El principal trabajo inmediato no consiste en agregar funcionalidades avanzadas, sino en terminar la reorganización del prototipo, establecer límites claros entre los módulos y verificar que las operaciones actuales continúen funcionando.

---

# 8. Próximas tareas acordadas

El orden de trabajo establecido durante la conversación anterior es el siguiente.

## Fase 1. Finalizar la reorganización del prototipo

### Tarea 1. Terminar `interfaz.py`

Continuar organizando las funciones de captura y presentación.

La función `solicitar_datos_precio()` ya tiene una estructura aceptada:

```python
def solicitar_datos_precio():
    codigo = input("Ingrese el código del producto: ")
    precio_nuevo = input("Ingrese el nuevo precio del producto: ")

    return {
        "codigo": codigo,
        "precio": precio_nuevo
    }
```

Su responsabilidad es solicitar los datos y devolverlos, sin realizar conversiones ni aplicar reglas de negocio.

También existe `solicitar_dato_busqueda(opcion_submenu)`, que permite solicitar el código o la categoría según la opción seleccionada.

### Tarea 2. Crear `acciones.py`

Este módulo será responsable de procesar los datos recibidos desde la interfaz y coordinar las operaciones con las clases del dominio.

Entre sus responsabilidades previstas:

- Convertir los datos a los tipos correspondientes.
- Validar las entradas.
- Buscar los productos necesarios.
- Ejecutar las operaciones del inventario.
- Interpretar los resultados.
- Devolver información que la interfaz pueda presentar.

La implementación debe realizarse de manera incremental.

### Tarea 3. Limpiar `main.py`

Una vez implementadas las acciones:

- Reducir la lógica de negocio presente en `main.py`.
- Utilizar las funciones de `interfaz.py`.
- Coordinar las operaciones mediante `acciones.py`.
- Mantener el ciclo principal y la navegación de menús.

### Tarea 4. Probar el prototipo

Comprobar que las operaciones anteriores continúen funcionando después de la refactorización.

No se debe considerar completada la reorganización únicamente porque los archivos estén separados.

Es necesario verificar el comportamiento del programa.

## Fase 2. Fortalecer la calidad del prototipo

Después de terminar la reorganización:

- Revisar las validaciones.
- Mejorar los mensajes de error.
- Evitar solicitudes repetidas de información válida.
- Revisar los casos límite de las operaciones de inventario.
- Incorporar pruebas unitarias para la lógica de negocio.

## Fase 3. Definir la arquitectura de la siguiente versión

Una vez estabilizado el prototipo:

- Evaluar y seleccionar el mecanismo de almacenamiento.
- Diseñar el modelo de ventas con múltiples productos.
- Definir la aplicación de impuestos.
- Diseñar la gestión de usuarios y permisos.
- Formalizar las reglas de negocio.
- Planificar la futura interfaz gráfica.

Estas tareas no deben adelantarse sin comprender y estabilizar la implementación actual.

---

# 9. Registro de decisiones y asuntos abiertos

Esta tabla sirve como referencia para evitar confundir propuestas con acuerdos definitivos.

| Tema                             | Clasificación        | Situación                                          |
| -------------------------------- | -------------------- | -------------------------------------------------- |
| Python                           | Confirmado           | Lenguaje principal.                                |
| Programación orientada a objetos | Confirmado           | Modelo actual basado en clases.                    |
| Prototipo de consola             | Confirmado           | Etapa inicial del desarrollo.                      |
| Separación de interfaz y dominio | Confirmado           | Principio arquitectónico.                          |
| `datos_prueba.py`                | Confirmado           | Separación de datos de prueba realizada.           |
| `acciones.py`                    | Confirmado           | Módulo previsto para completar la refactorización. |
| SQLite                           | Propuesto            | Falta decisión definitiva.                         |
| Excel                            | Requisito de alcance | Falta definir su función concreta.                 |
| Ventas múltiples                 | Requisito aceptado   | Falta implementación.                              |
| Impuesto fijo                    | Requisito aceptado   | Falta especificación detallada.                    |
| Usuarios múltiples               | Requisito aceptado   | Falta definir roles y permisos.                    |
| Códigos consecutivos             | Requisito previsto   | Falta implementación.                              |
| GUI                              | Objetivo futuro      | Tecnología pendiente.                              |
| Persistencia                     | Objetivo futuro      | Mecanismo pendiente.                               |
| Pruebas automatizadas            | Necesidad de calidad | Estrategia pendiente.                              |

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

**Último punto de trabajo identificado: refactorización de `interfaz.py`.**

La última función revisada y aceptada fue `solicitar_datos_precio()`, cuya responsabilidad consiste en solicitar el código del producto y el nuevo precio, devolviendo ambos valores en un diccionario.

La conversión numérica y las validaciones deben realizarse posteriormente en `acciones.py`.

También se implementó `solicitar_dato_busqueda(opcion_submenu)` para centralizar la captura de los criterios de búsqueda.

## Siguiente paso

Continuar revisando y completando `interfaz.py` antes de comenzar con `acciones.py`.

No comenzar todavía la implementación de SQLite, Excel, GUI ni ventas múltiples.

Primero debe finalizarse y probarse la separación de responsabilidades del prototipo actual.

---

# 12. Consideraciones sobre este documento

Este documento representa el estado del proyecto al 9 de diciembre de 2026, según:

- El historial disponible de la conversación `inventory-management-system`.
- Los archivos README.md, clases.py, datos_prueba.py, interfaz.py y main.py disponibles en el Proyecto.
- Los acuerdos y decisiones recuperados de conversaciones anteriores.

Las funcionalidades se clasifican según la evidencia disponible. Una propuesta no se considera una decisión definitiva y una funcionalidad discutida no se considera implementada sin evidencia en el código.

Cuando se incorporen cambios arquitectónicos, se implementen funcionalidades o se modifiquen decisiones, este documento deberá actualizarse.

**Objetivo de referencia:** desarrollar un sistema funcional, mantenible y profesional, comprendiendo y justificando las decisiones técnicas durante todo el proceso de construcción.
