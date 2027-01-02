from clases import Producto
from decimal import Decimal


def agregar_producto(inventario, datos_producto):
    if not isinstance(datos_producto, dict):
        return {
            "exito": False,
            "mensaje": "Los datos del producto tienen un formato inválido.",
            "codigo": None,
        }
    claves_obligatorias = {
        "nombre",
        "categoria",
        "costo",
        "precio",
        "cantidad",
        "tasa_impuesto",
    }
    claves_recibidas = set(datos_producto)
    if not claves_obligatorias.issubset(claves_recibidas):
        return {
            "exito": False,
            "mensaje": "El producto no cuenta con todos los datos necesarios para ser agregado.",
            "codigo": None,
        }
    if not isinstance(datos_producto["nombre"], str):
        return {
            "exito": False,
            "mensaje": "El nombre del producto debe ser una cadena de texto.",
            "codigo": None,
        }
    if not datos_producto["nombre"].strip():
        return {
            "exito": False,
            "mensaje": "El nombre del producto no puede estar vacío.",
            "codigo": None,
        }
    nombre = datos_producto["nombre"].strip()
    if not isinstance(datos_producto["categoria"], str):
        return {
            "exito": False,
            "mensaje": "La categoría del producto debe ser una cadena de texto.",
            "codigo": None,
        }
    if not datos_producto["categoria"].strip():
        return {
            "exito": False,
            "mensaje": "La categoría del producto no puede estar vacía.",
            "codigo": None,
        }
    categoria = datos_producto["categoria"].strip()
    productos_categoria = inventario.buscar_por_categoria(categoria)

    if productos_categoria:
        categoria = productos_categoria[0].categoria

    if isinstance(datos_producto["costo"], bool):
        return {
            "exito": False,
            "mensaje": "El costo debe ser un número válido.",
            "codigo": None,
        }
    try:
        costo = float(datos_producto["costo"])
    except (ValueError, TypeError):
        return {
            "exito": False,
            "mensaje": "El costo debe ser un número válido.",
            "codigo": None,
        }
    if costo < 0:
        return {
            "exito": False,
            "mensaje": "El costo no puede ser un número negativo.",
            "codigo": None,
        }

    if isinstance(datos_producto["precio"], bool):
        return {
            "exito": False,
            "mensaje": "El precio debe ser un número válido.",
            "codigo": None,
        }
    try:
        precio = float(datos_producto["precio"])
    except (ValueError, TypeError):
        return {
            "exito": False,
            "mensaje": "El precio debe ser un número válido.",
            "codigo": None,
        }
    if precio < 0:
        return {
            "exito": False,
            "mensaje": "El precio no puede ser un número negativo.",
            "codigo": None,
        }

    if type(datos_producto["cantidad"]) == int:
        cantidad = datos_producto["cantidad"]
    elif isinstance(datos_producto["cantidad"], str):
        cantidad = datos_producto["cantidad"].strip()
        if cantidad.isdigit():
            cantidad = int(cantidad)
        else:
            return {
                "exito": False,
                "mensaje": "La cantidad debe ser un número válido.",
                "codigo": None,
            }
    else:
        return {
            "exito": False,
            "mensaje": "La cantidad debe ser un número válido.",
            "codigo": None,
        }
    if cantidad < 0:
        return {
            "exito": False,
            "mensaje": "La cantidad no puede ser un número negativo.",
            "codigo": None,
        }

    if not isinstance(datos_producto["tasa_impuesto"], str):
        return {
            "exito": False,
            "mensaje": "La tasa de impuesto debe ser una cadena de texto.",
            "codigo": None,
        }
    tasa_impuesto = datos_producto["tasa_impuesto"].strip()
    if not tasa_impuesto:
        return {
            "exito": False,
            "mensaje": "La tasa de impuesto no puede estar vacía.",
            "codigo": None,
        }
    if tasa_impuesto == "1":
        tasa_impuesto = Decimal("0.01")
    elif tasa_impuesto == "2":
        tasa_impuesto = Decimal("0.13")
    else:
        return {
            "exito": False,
            "mensaje": "La opción de tasa de impuesto ingresada no es válida.",
            "codigo": None,
        }

    codigo = inventario.generar_codigo_producto()
    producto = Producto(
        codigo, nombre, categoria, costo, precio, cantidad, tasa_impuesto
    )
    if inventario.agregar_producto(producto):
        return {
            "exito": True,
            "mensaje": "Producto registrado exitosamente.",
            "codigo": codigo,
        }
    return {
        "exito": False,
        "mensaje": "No se pudo registrar el producto.",
        "codigo": None,
    }


def modificar_precio(inventario, datos_precio):
    if not isinstance(datos_precio, dict):
        return {
            "exito": False,
            "mensaje": "Los datos ingresados tienen un formato inválido.",
            "codigo": None,
            "precio": None,
        }
    claves_obligatorias = {"codigo", "precio"}
    claves_recibidas = set(datos_precio)
    if not claves_obligatorias.issubset(claves_recibidas):
        return {
            "exito": False,
            "mensaje": "No se cuenta con todos los datos necesarios para actualizar el precio del producto.",
            "codigo": None,
            "precio": None,
        }
    if not isinstance(datos_precio["codigo"], str):
        return {
            "exito": False,
            "mensaje": "El código debe ser una cadena de texto.",
            "codigo": None,
            "precio": None,
        }
    if not datos_precio["codigo"].strip():
        return {
            "exito": False,
            "mensaje": "El código del producto no puede estar vacío.",
            "codigo": None,
            "precio": None,
        }

    codigo = datos_precio["codigo"].strip()

    if isinstance(datos_precio["precio"], bool):
        return {
            "exito": False,
            "mensaje": "El nuevo precio debe ser un número válido.",
            "codigo": None,
            "precio": None,
        }
    try:
        precio = float(datos_precio["precio"])
    except (ValueError, TypeError):
        return {
            "exito": False,
            "mensaje": "El nuevo precio debe ser un número válido.",
            "codigo": None,
            "precio": None,
        }
    if precio < 0:
        return {
            "exito": False,
            "mensaje": "El nuevo precio no puede ser un número negativo.",
            "codigo": None,
            "precio": None,
        }

    producto = inventario.buscar_producto(codigo)
    if producto is not None:
        if producto.actualizar_precio(precio):
            return {
                "exito": True,
                "mensaje": "Precio actualizado correctamente.",
                "codigo": codigo,
                "precio": precio,
            }
        else:
            return {
                "exito": False,
                "mensaje": "No se pudo actualizar el precio del producto.",
                "codigo": None,
                "precio": None,
            }
    else:
        return {
            "exito": False,
            "mensaje": "El producto solicitado no existe.",
            "codigo": None,
            "precio": None,
        }


def aumentar_stock(inventario, datos_stock):
    if not isinstance(datos_stock, dict):
        return {
            "exito": False,
            "mensaje": "Los datos ingresados tienen un formato inválido.",
            "codigo": None,
            "stock": None,
        }

    claves_obligatorias = {"codigo", "cantidad"}
    claves_recibidas = set(datos_stock)
    if not claves_obligatorias.issubset(claves_recibidas):
        return {
            "exito": False,
            "mensaje": "No se cuenta con todos los datos necesarios para aumentar el stock del producto.",
            "codigo": None,
            "stock": None,
        }

    if not isinstance(datos_stock["codigo"], str):
        return {
            "exito": False,
            "mensaje": "El código debe ser una cadena de texto.",
            "codigo": None,
            "stock": None,
        }
    if not datos_stock["codigo"].strip():
        return {
            "exito": False,
            "mensaje": "El código del producto no puede estar vacío.",
            "codigo": None,
            "stock": None,
        }
    codigo = datos_stock["codigo"].strip()

    if type(datos_stock["cantidad"]) == int:
        cantidad = datos_stock["cantidad"]
    elif isinstance(datos_stock["cantidad"], str):
        cantidad = datos_stock["cantidad"].strip()
        if cantidad.isdigit():
            cantidad = int(cantidad)
        else:
            return {
                "exito": False,
                "mensaje": "La cantidad a aumentar debe ser un número válido.",
                "codigo": None,
                "stock": None,
            }
    else:
        return {
            "exito": False,
            "mensaje": "La cantidad a aumentar debe ser un número válido.",
            "codigo": None,
            "stock": None,
        }
    if cantidad <= 0:
        return {
            "exito": False,
            "mensaje": "La cantidad a aumentar debe ser un número positivo.",
            "codigo": None,
            "stock": None,
        }

    producto = inventario.buscar_producto(codigo)
    if producto is not None:
        if producto.aumentar_stock(cantidad):
            return {
                "exito": True,
                "mensaje": "Stock actualizado exitosamente.",
                "codigo": codigo,
                "stock": producto.cantidad,
            }
        else:
            return {
                "exito": False,
                "mensaje": "No se pudo actualizar el stock.",
                "codigo": None,
                "stock": None,
            }
    else:
        return {
            "exito": False,
            "mensaje": "El producto solicitado no existe.",
            "codigo": None,
            "stock": None,
        }


def buscar_producto(inventario, datos_busqueda):
    if not isinstance(datos_busqueda, dict):
        return {
            "exito": False,
            "mensaje": "Los datos ingresados tienen un formato inválido.",
            "resultado": None,
        }

    claves_obligatorias = {"criterio", "valor"}
    claves_recibidas = set(datos_busqueda)
    if not claves_obligatorias.issubset(claves_recibidas):
        return {
            "exito": False,
            "mensaje": "No se cuenta con todos los datos necesarios para realizar la búsqueda.",
            "resultado": None,
        }

    if not isinstance(datos_busqueda["criterio"], str):
        return {
            "exito": False,
            "mensaje": "El criterio de búsqueda debe ser una cadena de texto.",
            "resultado": None,
        }
    if not datos_busqueda["criterio"].strip():
        return {
            "exito": False,
            "mensaje": "El criterio de búsqueda no puede estar vacío.",
            "resultado": None,
        }
    criterio = datos_busqueda["criterio"].strip()

    if not isinstance(datos_busqueda["valor"], str):
        return {
            "exito": False,
            "mensaje": "El valor de búsqueda debe ser una cadena de texto.",
            "resultado": None,
        }
    if not datos_busqueda["valor"].strip():
        return {
            "exito": False,
            "mensaje": "El valor de búsqueda no puede estar vacío.",
            "resultado": None,
        }
    valor = datos_busqueda["valor"].strip()

    if criterio not in ("codigo", "categoria"):
        return {
            "exito": False,
            "mensaje": "El criterio de búsqueda ingresado no es válido.",
            "resultado": None,
        }

    if criterio == "codigo":
        resultado = inventario.buscar_producto(valor)
        if resultado is not None:
            return {
                "exito": True,
                "mensaje": "Producto encontrado exitosamente.",
                "resultado": resultado,
            }
        else:
            return {
                "exito": True,
                "mensaje": "No existe producto que corresponda al código ingresado.",
                "resultado": resultado,
            }

    elif criterio == "categoria":
        resultado = inventario.buscar_por_categoria(valor)
        if resultado:
            return {
                "exito": True,
                "mensaje": "Productos encontrados exitosamente.",
                "resultado": resultado,
            }
        else:
            return {
                "exito": True,
                "mensaje": "No hay productos que correspondan a la categoría ingresada.",
                "resultado": resultado,
            }


def eliminar_producto(inventario, codigo):
    if not isinstance(codigo, str):
        return {
            "exito": False,
            "mensaje": "El código del producto debe ser una cadena de texto.",
            "codigo": None,
        }
    if not codigo.strip():
        return {
            "exito": False,
            "mensaje": "El código del producto no puede estar vacío.",
            "codigo": None,
        }

    codigo = codigo.strip()
    if inventario.eliminar_producto(codigo):
        return {
            "exito": True,
            "mensaje": "Producto eliminado exitosamente.",
            "codigo": codigo,
        }
    else:
        return {
            "exito": False,
            "mensaje": "El código ingresado no corresponde a ningún producto del inventario.",
            "codigo": None,
        }


def consultar_inventario(inventario):
    productos = inventario.mostrar_productos()
    if productos:
        return {
            "exito": True,
            "mensaje": "Inventario consultado correctamente.",
            "resultado": productos,
        }
    else:
        return {
            "exito": True,
            "mensaje": "No hay productos registrados.",
            "resultado": productos,
        }


def consultar_stock_bajo(inventario, limite):
    if type(limite) == int:
        pass
    elif isinstance(limite, str):
        limite = limite.strip()
        if limite.isdigit():
            limite = int(limite)
        else:
            return {
                "exito": False,
                "mensaje": "El límite debe ser un número válido.",
                "resultado": None,
            }
    else:
        return {
            "exito": False,
            "mensaje": "El límite debe ser un número válido.",
            "resultado": None,
        }

    if limite < 0:
        return {
            "exito": False,
            "mensaje": "El límite no puede ser un número negativo.",
            "resultado": None,
        }
    else:
        productos = inventario.mostrar_stock_bajo(limite)
        if productos:
            return {
                "exito": True,
                "mensaje": "Consulta de stock bajo realizada correctamente.",
                "resultado": productos,
            }
        else:
            return {
                "exito": True,
                "mensaje": "No hay productos con un stock menor o igual al límite ingresado.",
                "resultado": productos,
            }


def registrar_venta(inventario, datos_venta):
    if not isinstance(datos_venta, dict):
        return {
            "exito": False,
            "mensaje": "Los datos de la venta tienen un formato inválido.",
            "venta": None,
        }

    claves_obligatorias = {"productos"}
    claves_recibidas = set(datos_venta)
    if not claves_obligatorias.issubset(claves_recibidas):
        return {
            "exito": False,
            "mensaje": "No se cuenta con todos los datos necesarios para registrar la venta.",
            "venta": None,
        }

    if not isinstance(datos_venta["productos"], list):
        return {
            "exito": False,
            "mensaje": "El formato de los productos debe ser una lista.",
            "venta": None,
        }

    if not datos_venta["productos"]:
        return {
            "exito": False,
            "mensaje": "La lista de productos está vacía.",
            "venta": None,
        }

    productos_normalizados = []
    claves_obligatorias_productos = {"codigo", "cantidad"}
    for producto in datos_venta["productos"]:
        if not isinstance(producto, dict):
            return {
                "exito": False,
                "mensaje": "Los elementos de la lista productos deben ser diccionarios.",
                "venta": None,
            }
        claves_recibidas_productos = set(producto)
        if not claves_obligatorias_productos.issubset(claves_recibidas_productos):
            return {
                "exito": False,
                "mensaje": "No se cuenta con todos los datos necesarios de los productos para registrar la venta.",
                "venta": None,
            }

        if not isinstance(producto["codigo"], str):
            return {
                "exito": False,
                "mensaje": "El código debe ser una cadena de texto.",
                "venta": None,
            }
        codigo = producto["codigo"].strip()
        if not codigo:
            return {
                "exito": False,
                "mensaje": "El código del producto no puede estar vacío.",
                "venta": None,
            }
        if not codigo.isdigit():
            return {
                "exito": False,
                "mensaje": "El código del producto debe contener únicamente dígitos.",
                "venta": None,
            }
        if len(codigo) < 3:
            return {
                "exito": False,
                "mensaje": "El código debe tener al menos tres caracteres.",
                "venta": None,
            }

        if type(producto["cantidad"]) is int:
            cantidad = producto["cantidad"]
        elif isinstance(producto["cantidad"], str):
            cantidad = producto["cantidad"].strip()
            if cantidad.isdecimal():
                cantidad = int(cantidad)
            else:
                return {
                    "exito": False,
                    "mensaje": "La cantidad a vender debe ser un número válido.",
                    "venta": None,
                }
        else:
            return {
                "exito": False,
                "mensaje": "La cantidad a vender debe ser un número válido.",
                "venta": None,
            }
        if cantidad <= 0:
            return {
                "exito": False,
                "mensaje": "La cantidad a vender debe ser un número positivo.",
                "venta": None,
            }
        productos_normalizados.append({"codigo": codigo, "cantidad": cantidad})

    cantidades_por_codigo = {}
    for producto in productos_normalizados:
        codigo = producto["codigo"]
        cantidad = producto["cantidad"]
        if codigo in cantidades_por_codigo:
            cantidades_por_codigo[codigo] += cantidad
        else:
            cantidades_por_codigo[codigo] = cantidad

    productos_consolidados = []
    for codigo, cantidad in cantidades_por_codigo.items():
        productos_consolidados.append({"codigo": codigo, "cantidad": cantidad})

    cliente = datos_venta.get("cliente")
    if cliente is not None:
        if not isinstance(cliente, str):
            return {
                "exito": False,
                "mensaje": "El nombre del cliente debe ser una cadena de texto.",
                "venta": None,
            }
        cliente = cliente.strip()
        if not cliente:
            return {
                "exito": False,
                "mensaje": "El nombre del cliente no puede contener únicamente espacios en blanco.",
                "venta": None,
            }

    venta = inventario.registrar_venta(productos_consolidados, cliente)
    if venta is None:
        return {
            "exito": False,
            "mensaje": "No se logró registrar la venta.",
            "venta": None,
        }
    return {
        "exito": True,
        "mensaje": "Venta registrada correctamente.",
        "venta": venta,
    }
