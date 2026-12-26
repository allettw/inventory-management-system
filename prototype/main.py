
from datos_prueba import crear_inventario_prueba
from interfaz import (
    mostrar_menu,
    mostrar_submenu_buscar,
    mostrar_submenu_reportes,
    mostrar_informacion_producto,
    mostrar_lista_productos,
    mostrar_historial_ventas,
    solicitar_opcion_menu,
    solicitar_datos_producto,
    solicitar_datos_venta,
    solicitar_datos_precio,
    solicitar_datos_stock,
    solicitar_dato_busqueda,
    solicitar_codigo_eliminar,
    solicitar_confirmacion,
    solicitar_limite_stock,
)
from acciones import agregar_producto


def mostrar_producto(producto):
    informacion = producto.mostrar_informacion()
    mostrar_informacion_producto(informacion)


def mostrar_productos(inventario, productos):
    informacion_productos = [
        producto.mostrar_informacion() for producto in productos
    ]

    if informacion_productos:
        mostrar_lista_productos(informacion_productos)
    else:
        print("No hay productos registrados.")


def main():
    inventario = crear_inventario_prueba()

    while True:
        mostrar_menu()
        opcion = solicitar_opcion_menu()

        try:
            opcion = int(opcion)

            if opcion == 1:
                datos_producto = solicitar_datos_producto()
                resultado = agregar_producto(inventario, datos_producto)

                print(resultado["mensaje"])

                if resultado["exito"]:
                    print(f"Código asignado: {resultado['codigo']}")

            elif opcion == 2:
                while True:
                    mostrar_submenu_buscar()

                    try:
                        opcion_submenu = int(solicitar_opcion_menu())

                        if opcion_submenu == 0:
                            print("Volviendo al menú principal...")
                            break

                        elif opcion_submenu in (1, 2):
                            datos_busqueda = solicitar_dato_busqueda(
                                str(opcion_submenu)
                            )

                            if datos_busqueda is None:
                                print("No se proporcionaron datos de búsqueda.")
                                continue

                            if datos_busqueda["criterio"] == "codigo":
                                producto = inventario.buscar_producto(
                                    datos_busqueda["valor"]
                                )

                                if producto is None:
                                    print(
                                        "El código ingresado no corresponde "
                                        "a ningún producto del inventario."
                                    )
                                else:
                                    print("Producto encontrado:")
                                    mostrar_producto(producto)

                            elif datos_busqueda["criterio"] == "categoria":
                                categoria = datos_busqueda["valor"]
                                productos = inventario.buscar_por_categoria(
                                    categoria
                                )

                                if productos:
                                    print(
                                        f"Los productos de la categoría "
                                        f"{categoria} son:"
                                    )
                                    mostrar_productos(inventario, productos)
                                else:
                                    print(
                                        "No hay elementos de la categoría "
                                        "buscada registrados en el inventario."
                                    )

                        else:
                            print("La opción ingresada no es válida.")

                    except ValueError:
                        print(
                            "Debe ingresar únicamente el número de la opción."
                        )

            elif opcion == 3:
                datos = solicitar_datos_precio()

                codigo = datos["codigo"]

                try:
                    nuevo_precio = float(datos["precio"])

                    if nuevo_precio < 0:
                        raise ValueError

                    producto = inventario.buscar_producto(codigo)

                    if producto is None:
                        print(
                            "El código ingresado no corresponde "
                            "a ningún producto del inventario."
                        )

                    elif producto.actualizar_precio(nuevo_precio):
                        print("Precio actualizado correctamente.")
                        mostrar_producto(producto)

                    else:
                        print("No se pudo actualizar el precio.")

                except (ValueError, TypeError):
                    print(
                        "Debe ingresar un precio numérico válido "
                        "y no negativo."
                    )

            elif opcion == 4:
                datos = solicitar_datos_stock()

                codigo = datos["codigo"]

                try:
                    cantidad = int(datos["cantidad"])

                    if cantidad <= 0:
                        raise ValueError

                    producto = inventario.buscar_producto(codigo)

                    if producto is None:
                        print(
                            "El código ingresado no corresponde "
                            "a ningún producto del inventario."
                        )

                    elif producto.aumentar_stock(cantidad):
                        print("Existencias actualizadas correctamente.")
                        mostrar_producto(producto)

                    else:
                        print("No se pudieron actualizar las existencias.")

                except (ValueError, TypeError):
                    print(
                        "Debe ingresar una cantidad expresada "
                        "en números enteros positivos."
                    )

            elif opcion == 5:
                codigo = solicitar_codigo_eliminar()
                producto = inventario.buscar_producto(codigo)

                if producto is None:
                    print(
                        "El código ingresado no corresponde "
                        "a ningún producto del inventario."
                    )
                    continue

                print("Producto seleccionado:")
                mostrar_producto(producto)

                while True:
                    confirmacion = solicitar_confirmacion()

                    if confirmacion is True:
                        if inventario.eliminar_producto(codigo):
                            print("Producto eliminado correctamente.")
                        else:
                            print("No se pudo eliminar el producto.")
                        break

                    elif confirmacion is False:
                        print("Eliminación cancelada.")
                        break

                    else:
                        print("Respuesta inválida. Ingrese S o N.")

            elif opcion == 6:
                productos = inventario.mostrar_productos()

                if productos:
                    print("\nINVENTARIO\n")
                    mostrar_lista_productos(productos)
                else:
                    print("No hay productos registrados.")

            elif opcion == 7:
                try:
                    limite = int(solicitar_limite_stock())

                    if limite < 0:
                        raise ValueError

                    productos = inventario.mostrar_stock_bajo(limite)

                    if productos:
                        print(
                            "\nPRODUCTOS CON EXISTENCIAS IGUALES "
                            "O INFERIORES AL LÍMITE\n"
                        )
                        mostrar_productos(inventario, productos)
                    else:
                        print(
                            "No hay productos con existencias menores "
                            "o iguales al número ingresado."
                        )

                except (ValueError, TypeError):
                    print("Debe ingresar un número entero no negativo.")

            elif opcion == 8:
                datos_venta = solicitar_datos_venta()

                try:
                    codigo = datos_venta["codigo"]
                    cantidad = int(datos_venta["cantidad"])

                    if cantidad <= 0:
                        raise ValueError

                    resultado = inventario.vender_producto(
                        codigo,
                        cantidad
                    )

                    if resultado is None:
                        producto = inventario.buscar_producto(codigo)

                        if producto is None:
                            print(
                                "El código ingresado no corresponde "
                                "a ningún producto del inventario."
                            )
                        else:
                            print(
                                "No se pudo realizar la venta. "
                                "Verifique que haya existencias suficientes."
                            )
                    else:
                        print("Venta realizada correctamente.")
                        print(
                            f"Producto: {resultado['nombre']}\n"
                            f"Código: {resultado['codigo']}\n"
                            f"Cantidad: {resultado['cantidad']}\n"
                            f"Precio unitario: ₡{resultado['precio']}\n"
                            f"Total: ₡{resultado['total']}"
                        )

                except (ValueError, TypeError):
                    print(
                        "Debe ingresar una cantidad expresada "
                        "en números enteros positivos."
                    )

            elif opcion == 9:
                historial = inventario.mostrar_historial()
                mostrar_historial_ventas(historial)

            elif opcion == 10:
                while True:
                    mostrar_submenu_reportes()

                    try:
                        opcion_submenu = int(solicitar_opcion_menu())

                        if opcion_submenu == 0:
                            print("Volviendo al menú principal...")
                            break

                        elif opcion_submenu == 1:
                            valor = inventario.calcular_valor_inventario()
                            print(
                                f"Valor total del inventario: ₡{valor}"
                            )

                        elif opcion_submenu == 2:
                            ingresos = inventario.calcular_ingresos_totales()
                            print(
                                f"Ingresos totales por ventas: ₡{ingresos}"
                            )

                        elif opcion_submenu == 3:
                            productos = inventario.producto_mayor_stock()

                            if productos:
                                print("Producto(s) con mayor stock:")
                                mostrar_productos(inventario, productos)
                            else:
                                print("No hay productos registrados.")

                        elif opcion_submenu == 4:
                            productos = inventario.producto_menor_stock()

                            if productos:
                                print("Producto(s) con menor stock:")
                                mostrar_productos(inventario, productos)
                            else:
                                print("No hay productos registrados.")

                        elif opcion_submenu == 5:
                            productos = inventario.producto_mayor_utilidad()

                            if productos:
                                print("Producto(s) con mayor utilidad:")

                                for producto in productos:
                                    mostrar_producto(producto)
                                    print(
                                        f"Utilidad: "
                                        f"₡{producto.calcular_utilidad()}"
                                    )
                            else:
                                print("No hay productos registrados.")

                        else:
                            print("La opción ingresada no es válida.")

                    except ValueError:
                        print(
                            "Debe ingresar únicamente el número "
                            "de la opción."
                        )

            elif opcion == 0:
                print("Saliendo del sistema...")
                break

            else:
                print(
                    "El número ingresado no corresponde "
                    "a ninguna opción válida."
                )

        except (ValueError, TypeError):
            print(
                "Debe ingresar únicamente el número "
                "de la opción que desea seleccionar."
            )


if __name__ == "__main__":
    main()

