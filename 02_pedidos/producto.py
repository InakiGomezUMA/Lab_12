class Producto:
    def __init__(self, nombre: str, precio: float) -> None:
        if not isinstance(precio, (int, float)) or isinstance(precio, bool) or precio <= 0:
            raise ValueError("El precio del producto debe ser mayor que 0.")
        self.nombre = nombre
        self.precio = float(precio)

    def mostrar_info(self) -> str:
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"