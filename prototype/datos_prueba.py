from decimal import Decimal

from clases import Producto, Inventario


def crear_inventario_prueba():
    inventario = Inventario()

    inventario.agregar_producto(
        Producto(
            "001", "Bolsa de basura pequeña", "Bolsas", 800, 1200, 50, Decimal("0.01")
        )
    )
    inventario.agregar_producto(
        Producto(
            "002", "Bolsa de basura mediana", "Bolsas", 1200, 1800, 35, Decimal("0.01")
        )
    )
    inventario.agregar_producto(
        Producto(
            "003", "Bolsa de basura grande", "Bolsas", 1800, 2500, 20, Decimal("0.01")
        )
    )
    inventario.agregar_producto(
        Producto(
            "004",
            "Desinfectante multiusos",
            "Limpieza",
            1500,
            2200,
            40,
            Decimal("0.13"),
        )
    )
    inventario.agregar_producto(
        Producto("005", "Cloro 1 litro", "Limpieza", 900, 1400, 60, Decimal("0.13"))
    )
    inventario.agregar_producto(
        Producto(
            "006", "Detergente en polvo", "Limpieza", 2100, 2900, 15, Decimal("0.13")
        )
    )
    inventario.agregar_producto(
        Producto("007", "Jabón líquido", "Limpieza", 2500, 3500, 8, Decimal("0.13"))
    )
    inventario.agregar_producto(
        Producto(
            "008", "Esponja multiusos", "Accesorios", 300, 600, 100, Decimal("0.13")
        )
    )
    inventario.agregar_producto(
        Producto(
            "009", "Guantes de limpieza", "Accesorios", 700, 1100, 5, Decimal("0.13")
        )
    )
    inventario.agregar_producto(
        Producto("010", "Escoba", "Accesorios", 2500, 3800, 0, Decimal("0.13"))
    )

    return inventario
