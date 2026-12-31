from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime
from re import sub


class Producto:
    def __init__(
        self, codigo, nombre, categoria, costo, precio, cantidad, tasa_impuesto
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.costo = costo
        self.precio = precio
        self.cantidad = cantidad
        self.tasa_impuesto = tasa_impuesto

    def mostrar_informacion(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "costo": self.costo,
            "precio": self.precio,
            "cantidad": self.cantidad,
            "tasa_impuesto": self.tasa_impuesto,
        }

    def actualizar_precio(self, nuevo_precio):
        if nuevo_precio >= 0:
            self.precio = nuevo_precio
            return True
        return False

    def aumentar_stock(self, cantidad):
        if type(cantidad) is int and cantidad > 0:
            self.cantidad += cantidad
            return True
        return False

    def disminuir_stock(self, cantidad):
        if type(cantidad) is int and cantidad > 0 and cantidad <= self.cantidad:
            self.cantidad -= cantidad
            return True
        return False

    def calcular_utilidad(self):
        utilidad = self.precio - self.costo
        return utilidad


class Inventario:
    def __init__(self):
        self.productos = []
        self.historial_ventas = []
        self._ultimo_codigo = 0
        self._ultima_venta_id = 0

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            if (
                isinstance(producto.codigo, str)
                and producto.codigo.isdigit()
                and int(producto.codigo) > 0
            ):
                if producto.codigo == str(int(producto.codigo)).zfill(3):
                    if not self.buscar_producto(producto.codigo):
                        self.productos.append(producto)
                        if int(producto.codigo) > self._ultimo_codigo:
                            self._ultimo_codigo = int(producto.codigo)
                        return True
        return False

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def eliminar_producto(self, codigo):
        producto = self.buscar_producto(codigo)
        if producto is not None:
            self.productos.remove(producto)
            return True
        return False

    def mostrar_productos(self):
        informacion = []
        for producto in self.productos:
            informacion.append(producto.mostrar_informacion())
        return informacion

    def buscar_por_categoria(self, categoria):
        productos_categoria = []
        for producto in self.productos:
            if producto.categoria.casefold() == categoria.casefold():
                productos_categoria.append(producto)
        return productos_categoria

    def mostrar_stock_bajo(self, limite):
        productos_stock_bajo = []
        for producto in self.productos:
            if producto.cantidad <= limite:
                productos_stock_bajo.append(producto)
        return productos_stock_bajo

    def calcular_valor_inventario(self):
        valor = 0
        for producto in self.productos:
            costo_total = producto.costo * producto.cantidad
            valor += costo_total
        return valor

    def vender_producto(self, codigo, cantidad):
        producto = self.buscar_producto(codigo)
        if producto is not None:
            if cantidad > 0 and cantidad <= producto.cantidad:
                if producto.disminuir_stock(cantidad):
                    total_venta = producto.precio * cantidad
                    reporte_venta = {
                        "codigo": producto.codigo,
                        "nombre": producto.nombre,
                        "cantidad": cantidad,
                        "precio": producto.precio,
                        "total": total_venta,
                    }
                    self.historial_ventas.append(reporte_venta)
                    return reporte_venta
        return None

    def mostrar_historial(self):
        return self.historial_ventas

    def calcular_ingresos_totales(self):
        ingresos_totales = 0
        if self.historial_ventas != []:
            for venta in self.historial_ventas:
                ingresos_totales += venta["total"]
            return ingresos_totales
        else:
            return 0

    def producto_mayor_stock(self):
        cantidad_mayor = -1
        mayor_stock = []
        if self.productos != []:
            for producto in self.productos:
                if producto.cantidad > cantidad_mayor:
                    cantidad_mayor = producto.cantidad
            for producto in self.productos:
                if producto.cantidad == cantidad_mayor:
                    mayor_stock.append(producto)
        return mayor_stock

    def producto_menor_stock(self):
        menor_stock = []
        if self.productos != []:
            cantidad_menor = self.productos[0].cantidad
            for producto in self.productos:
                if producto.cantidad < cantidad_menor:
                    cantidad_menor = producto.cantidad
            for producto in self.productos:
                if producto.cantidad == cantidad_menor:
                    menor_stock.append(producto)
        return menor_stock

    def producto_mayor_utilidad(self):
        mayor_utilidad = []
        if self.productos != []:
            utilidad_mayor = self.productos[0].calcular_utilidad()
            for producto in self.productos:
                if producto.calcular_utilidad() > utilidad_mayor:
                    utilidad_mayor = producto.calcular_utilidad()
            for producto in self.productos:
                if producto.calcular_utilidad() == utilidad_mayor:
                    mayor_utilidad.append(producto)
        return mayor_utilidad

    def total_productos(self):
        return len(self.productos)

    def generar_codigo_producto(self):
        self._ultimo_codigo += 1
        return str(self._ultimo_codigo).zfill(3)

    def registrar_venta(self, productos, cliente=None):
        if not productos:
            return None
        productos_preparados = []
        for item in productos:
            codigo = item["codigo"]
            cantidad = item["cantidad"]
            if type(cantidad) is not int or cantidad <= 0:
                return None
            producto = self.buscar_producto(codigo)
            if producto is None:
                return None
            if producto.cantidad < cantidad:
                return None
            productos_preparados.append((producto, cantidad))

        detalles_venta = []
        subtotal = Decimal("0")
        impuesto = Decimal("0")
        for producto, cantidad in productos_preparados:
            precio_unitario = Decimal(str(producto.precio))
            impuesto_unitario = (precio_unitario * producto.tasa_impuesto).quantize(
                Decimal("1"), rounding=ROUND_HALF_UP
            )
            total_unitario = precio_unitario + impuesto_unitario
            subtotal += precio_unitario * cantidad
            impuesto += impuesto_unitario * cantidad
            detalles_venta.append(
                {
                    "codigo": producto.codigo,
                    "nombre": producto.nombre,
                    "cantidad": cantidad,
                    "precio_unitario": precio_unitario,
                    "impuesto_unitario": impuesto_unitario,
                    "total_unitario": total_unitario,
                }
            )
        total = subtotal + impuesto
        identificador = f"V{self._ultima_venta_id + 1:03d}"
        venta = {
            "id_venta": identificador,
            "fecha_hora": datetime.now(),
            "cliente": cliente,
            "productos": detalles_venta,
            "subtotal": subtotal,
            "impuesto": impuesto,
            "total": total,
        }

        productos_descontados = []
        for producto, cantidad in productos_preparados:
            if producto.disminuir_stock(cantidad):
                productos_descontados.append((producto, cantidad))
            else:
                productos_no_restaurados = []
                for producto_descontado, cantidad_descontada in productos_descontados:
                    if not producto_descontado.aumentar_stock(cantidad_descontada):
                        productos_no_restaurados.append(producto_descontado.codigo)

                if productos_no_restaurados:
                    raise RuntimeError(
                        f"No fue posible restaurar el stock de los productos: "
                        f"{productos_no_restaurados}"
                    )
                return None
        try:
            self.historial_ventas.append(venta)
        except Exception:
            productos_no_restaurados = []
            for producto_descontado, cantidad_descontada in productos_descontados:
                if not producto_descontado.aumentar_stock(cantidad_descontada):
                    productos_no_restaurados.append(producto_descontado.codigo)

            if productos_no_restaurados:
                raise RuntimeError(
                    f"No fue posible restaurar el stock de los productos: "
                    f"{productos_no_restaurados}"
                )
            raise
        self._ultima_venta_id += 1
        return venta
