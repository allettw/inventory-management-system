def mostrar_menu():
    print("""
=================================
      SISTEMA DE INVENTARIO
=================================
1. Agregar producto
2. Buscar producto
3. Modificar precio
4. Aumentar existencias
5. Eliminar producto
6. Mostrar todos los productos
7. Mostrar productos con stock bajo
8. Realizar venta
9. Mostrar historial de ventas
10. Mostrar reportes
0. Salir\n
          """)


def mostrar_submenu_buscar():
    print("""
====== BUSCAR PRODUCTO ======

1. Buscar por código
2. Buscar por categoría
0. Volver al menú principal\n
          """)


def mostrar_submenu_reportes():
    print("""
========== REPORTES ==========

1. Valor total del inventario
2. Ingresos totales por ventas
3. Producto(s) con mayor stock
4. Producto(s) con menor stock
5. Producto(s) con mayor utilidad
0. Volver al menú principal\n
          """)


def solicitar_tasa_impuesto():
    print("""
====== TASA DE IMPUESTO ======

1. 1% - Bolsas de basura y papel higiénico
2. 13% - Otros productos
""")
    return input("Seleccione la tasa de impuesto: ")


def solicitar_opcion_menu():
    return input("Ingrese el número de la opción que desea seleccionar: ")


def mostrar_informacion_producto(info_producto):
    print(f"""
Código: {info_producto["codigo"]} | Nombre: {info_producto["nombre"]} | Categoría: {info_producto["categoria"]} | Costo: {info_producto["costo"]} | Precio: {info_producto["precio"]} | Cantidad: {info_producto["cantidad"]} | Tasa de impuesto: {info_producto["tasa_impuesto"] * 100:g}%
          """)


def mostrar_lista_productos(productos):
    for producto in productos:
        mostrar_informacion_producto(producto)


def mostrar_historial_ventas(historial):
    if historial:
        for venta in historial:
            print(f"""
Identificador: {venta["id_venta"]}
Fecha y hora: {venta["fecha_hora"]}
                """)
            if venta["cliente"] is not None:
                print(f"""
Cliente: {venta["cliente"]}
                """)
            for detalles in venta["productos"]:
                print(f"""
Codigo: {detalles["codigo"]}
Nombre: {detalles["nombre"]}
Cantidad: {detalles["cantidad"]}
Precio unitario: {detalles["precio_unitario"]}
Impuesto unitario: {detalles["impuesto_unitario"]}
Total unitario: {detalles["total_unitario"]}
                """)
            print(f"""
Subtotal: {venta["subtotal"]}
Impuesto: {venta["impuesto"]}
Total: {venta["total"]}
            """)

    else:
        print("No hay ventas registradas")


def solicitar_datos_producto():
    nombre = input("Ingrese el nombre del producto: ")
    categoria = input("Ingrese la categoria del producto: ")
    costo = input("Ingrese el costo del producto: ")
    precio = input("Ingrese el precio del producto: ")
    cantidad = input("Ingrese la cantidad del producto: ")
    tasa_impuesto = solicitar_tasa_impuesto()

    return {
        "nombre": nombre,
        "categoria": categoria,
        "costo": costo,
        "precio": precio,
        "cantidad": cantidad,
        "tasa_impuesto": tasa_impuesto,
    }


def solicitar_datos_venta():
    productos = []
    while True:
        codigo = input("Ingrese el código del producto que desea vender: ")
        cantidad_venta = input("Ingrese la cantidad a vender: ")
        productos.append({"codigo": codigo, "cantidad": cantidad_venta})
        seleccion = input(
            "Ingrese 'S' si desea agregar otro producto, otra tecla en caso contrario: "
        )
        if seleccion.strip().upper() != "S":
            break
    cliente = input(
        "Ingrese el nombre del cliente si desea registrarlo, en caso contrario presione ENTER: "
    )
    if cliente == "":
        cliente = None
    return {"productos": productos, "cliente": cliente}


def solicitar_dato_busqueda(opcion_submenu):
    if opcion_submenu == "1":
        codigo = input("Ingrese el código del producto que desea buscar: ")
        return {"criterio": "codigo", "valor": codigo}
    elif opcion_submenu == "2":
        categoria = input("Ingrese la categoria que desea buscar: ")
        return {"criterio": "categoria", "valor": categoria}


def solicitar_datos_precio():
    codigo = input("Ingrese el código del producto: ")
    precio_nuevo = input("Ingrese el nuevo precio del producto: ")
    return {"codigo": codigo, "precio": precio_nuevo}


def solicitar_datos_stock():
    codigo = input("Ingrese el código del producto: ")
    cantidad = input("Ingrese la cantidad a aumentar del producto: ")
    return {"codigo": codigo, "cantidad": cantidad}


def solicitar_codigo_eliminar():
    codigo = input("Ingrese el código del producto: ")
    return codigo


def solicitar_confirmacion():
    confirmacion = input(
        "Ingrese 'S' si desea confirmar la eliminación del producto, 'N' en caso contrario: "
    )
    confirmacion = confirmacion.strip().upper()
    if confirmacion == "S":
        return True
    elif confirmacion == "N":
        return False
    return None


def solicitar_limite_stock():
    limite = input("Ingrese el límite de stock: ")
    return limite
