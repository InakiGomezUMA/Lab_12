class Articulo:
    def __init__(self, nombre: str, stock: int) -> None:
        if stock < 0:
            raise ValueError("El stock inicial no puede ser negativo.")
        self.nombre = nombre
        self._stock = stock

    def vender(self, cantidad: int) -> bool:
        if cantidad > 0 and cantidad <= self._stock:
            self._stock -= cantidad
            return True
        return False

    def consultar_stock(self) -> int:
        return self._stock


if __name__ == "__main__":
    articulo = Articulo("Sensor", 3)

    # Caso 1: cantidad mayor al stock disponible (debe rechazarse)
    print("¿Venta de 5 permitida?", articulo.vender(5))
    print("Stock tras intento de 5 (esperado: 3):", articulo.consultar_stock())

    # Caso 2: venta válida dentro del stock disponible (debe aceptarse)
    print("¿Venta de 3 permitida?", articulo.vender(3))
    print("Stock tras venta de 3 (esperado: 0):", articulo.consultar_stock())

    # Caso 3: stock agotado (debe rechazarse)
    print("¿Venta de 1 con stock 0 permitida?", articulo.vender(1))
    print("Stock final con stock 0 (esperado: 0):", articulo.consultar_stock())
