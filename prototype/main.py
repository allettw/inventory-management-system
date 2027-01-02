from clases import Producto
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
from acciones import (
    agregar_producto,
    eliminar_producto,
    modificar_precio,
    aumentar_stock,
    buscar_producto,
    consultar_inventario,
    consultar_stock_bajo,
    registrar_venta,
)


def mostrar_producto(producto):
    informacion = producto.mostrar_informacion()
    mostrar_informacion_producto(informacion)


def mostrar_productos(productos):
    informacion_productos = [producto.mostrar_informacion() for producto in productos]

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
        except ValueError:
            print("Debe ingresar únicamente el número de la opción.")
            continue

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
                except ValueError:
                    print("Debe ingresar únicamente el número de la opción.")
                    continue

                if opcion_submenu == 0:
                    print("Volviendo al menú principal...")
                    break

                elif opcion_submenu in (1, 2):
                    datos_busqueda = solicitar_dato_busqueda(str(opcion_submenu))

                else:
                    print("La opción ingresada no es válida.")
                    continue

                resultado = buscar_producto(inventario, datos_busqueda)

                print(resultado["mensaje"])

                if resultado["exito"]:
                    datos = resultado["resultado"]

                    if isinstance(datos, Producto):
                        mostrar_producto(datos)

                    elif isinstance(datos, list):
                        if datos:
                            mostrar_productos(datos)

        elif opcion == 3:
            datos_precio = solicitar_datos_precio()
            resultado = modificar_precio(inventario, datos_precio)

            print(resultado["mensaje"])
            if resultado["exito"]:
                print(f"Precio nuevo: {resultado['precio']}")

        elif opcion == 4:
            datos_stock = solicitar_datos_stock()
            resultado = aumentar_stock(inventario, datos_stock)

            print(resultado["mensaje"])
            if resultado["exito"]:
                print(f"Stock actualizado: {resultado['stock']}")

        elif opcion == 5:
            codigo = solicitar_codigo_eliminar()
            producto = inventario.buscar_producto(codigo)

            if producto is not None:
                print("Producto seleccionado:")
                mostrar_producto(producto)
                while True:
                    confirmacion = solicitar_confirmacion()

                    if confirmacion is True:
                        resultado = eliminar_producto(inventario, codigo)
                        print(resultado["mensaje"])
                        break

                    elif confirmacion is False:
                        print("Eliminación cancelada.")
                        break

                    else:
                        print("Respuesta inválida. Ingrese S o N.")
            else:
                print("El producto a eliminar no existe.")

        elif opcion == 6:
            resultado = consultar_inventario(inventario)

            print(resultado["mensaje"])
            mostrar_lista_productos(resultado["resultado"])

        elif opcion == 7:
            limite = solicitar_limite_stock()
            resultado = consultar_stock_bajo(inventario, limite)

            print(resultado["mensaje"])

            if resultado["exito"] and resultado["resultado"]:
                print("\nPRODUCTOS CON EXISTENCIAS IGUALES O INFERIORES AL LÍMITE\n")
                mostrar_productos(resultado["resultado"])

        elif opcion == 8:
            datos_venta = solicitar_datos_venta()
            resultado = registrar_venta(inventario, datos_venta)

            print(resultado["mensaje"])
            if resultado["exito"]:
                mostrar_historial_ventas([resultado["venta"]])

        elif opcion == 9:
            historial = inventario.mostrar_historial()
            mostrar_historial_ventas(historial)

        elif opcion == 10:
            while True:
                mostrar_submenu_reportes()

                try:
                    opcion_submenu = int(solicitar_opcion_menu())
                except ValueError:
                    print("Debe ingresar únicamente el número de la opción.")
                    continue

                if opcion_submenu == 0:
                    print("Volviendo al menú principal...")
                    break

                elif opcion_submenu == 1:
                    valor = inventario.calcular_valor_inventario()
                    print(f"Valor total del inventario: ₡{valor}")

                elif opcion_submenu == 2:
                    ingresos = inventario.calcular_ingresos_totales()
                    print(f"Ingresos totales por ventas: ₡{ingresos}")

                elif opcion_submenu == 3:
                    productos = inventario.producto_mayor_stock()

                    if productos:
                        print("Producto(s) con mayor stock:")
                        mostrar_productos(productos)
                    else:
                        print("No hay productos registrados.")

                elif opcion_submenu == 4:
                    productos = inventario.producto_menor_stock()

                    if productos:
                        print("Producto(s) con menor stock:")
                        mostrar_productos(productos)
                    else:
                        print("No hay productos registrados.")

                elif opcion_submenu == 5:
                    productos = inventario.producto_mayor_utilidad()

                    if productos:
                        print("Producto(s) con mayor utilidad:")

                        for producto in productos:
                            mostrar_producto(producto)
                            print(f"Utilidad: ₡{producto.calcular_utilidad()}")
                    else:
                        print("No hay productos registrados.")

                else:
                    print("La opción ingresada no es válida.")

        elif opcion == 0:
            print("Saliendo del sistema...")
            break

        else:
            print("El número ingresado no corresponde a ninguna opción válida.")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
