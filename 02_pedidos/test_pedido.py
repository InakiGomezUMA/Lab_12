import pytest

from pedido import Pedido
from producto import Producto


def test_total_dos_productos() -> None:
    p1 = Producto("Sensor Ultrasónico", 4.00)
    p2 = Producto("Servomotor SG90", 5.50)
    pedido = Pedido("Ana")

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    assert pedido.calcular_total() == pytest.approx(9.50)


def test_pedido_vacio() -> None:
    pedido = Pedido("Luis")

    assert pedido._productos == []
    assert pedido.calcular_total() == 0.0
    assert "Sin productos" in pedido.mostrar_resumen()


def test_rechazo_tipo_incorrecto() -> None:
    pedido = Pedido("María")

    with pytest.raises(TypeError):
        pedido.agregar_producto("no es un Producto")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        pedido.agregar_producto(100)  # type: ignore[arg-type]


def test_precio_invalido_lanza_value_error() -> None:
    with pytest.raises(ValueError):
        Producto("Cable USB", 0)

    with pytest.raises(ValueError):
        Producto("Resistencia", -2.5)