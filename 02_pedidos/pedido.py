from producto import Producto


class Pedido:
    def __init__(self, cliente: str) -> None:
        self.cliente = cliente
        self._productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar instancias de Producto al pedido.")
        self._productos.append(producto)

    def calcular_total(self) -> float:
        return sum(producto.precio for producto in self._productos)

    def mostrar_resumen(self) -> str:
        if not self._productos:
            return f"Cliente: {self.cliente} | Sin productos | Total: $0.00"
        detalle = ", ".join(f"{p.nombre} (${p.precio:.2f})" for p in self._productos)
        return f"Cliente: {self.cliente} | Productos: {detalle} | Total: ${self.calcular_total():.2f}"