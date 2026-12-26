from clases import Producto


def agregar_producto(inventario, datos_producto):
    if not isinstance(datos_producto, dict):
        return {
            "exito": False,
            "mensaje": "Los datos del producto tienen un formato inválido.",
            "codigo": None,
        }
    claves_obligatorias = {"nombre", "categoria", "costo", "precio", "cantidad"}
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
    try:
        cantidad = int(datos_producto["cantidad"])
    except (ValueError, TypeError):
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
    codigo = inventario.generar_codigo_producto()
    producto = Producto(codigo, nombre, categoria, costo, precio, cantidad)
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

    try:
        cantidad = int(datos_stock["cantidad"])
    except (ValueError, TypeError):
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

