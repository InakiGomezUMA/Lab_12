from pedido import Pedido
from producto import Producto


def main() -> None:
    p1 = Producto("Multímetro Digital", 35.50)
    p2 = Producto("Protoboard 830 Puntos", 6.25)

    pedido = Pedido("Inaki Gomez")
    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    print(f"Total del pedido: ${pedido.calcular_total():.2f}")
    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()