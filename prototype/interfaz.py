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


def mostrar_informacion_producto(info_producto):
    print(f"""
          Código: {info_producto["codigo"]} | Nombre: {info_producto["nombre"]} | Categoria {info_producto["categoria"]} | Costo: {info_producto["costo"]} | Precio: {info_producto["precio"]} | Cantidad: {info_producto["cantidad"]}
          """)
