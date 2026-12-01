from biblioteca import Biblioteca, Libro


def test_buscar_titulo_existente() -> None:
    bib = Biblioteca()
    libro1 = Libro("Cálculo de una Variable", "James Stewart", 2012)
    libro2 = Libro("Álgebra Lineal y sus Aplicaciones", "David C. Lay", 2016)
    bib.agregar_libro(libro1)
    bib.agregar_libro(libro2)

    encontrado = bib.buscar_por_titulo("Álgebra Lineal y sus Aplicaciones")

    assert encontrado is libro2
    assert encontrado.autor == "David C. Lay"
    assert bib.buscar_por_titulo("Libro No Registrado") is None


def test_rechazo_segundo_prestamo() -> None:
    bib = Biblioteca()
    libro = Libro("Física Universitaria", "Young y Freedman", 2018)
    bib.agregar_libro(libro)

    primer_intento = bib.prestar_por_titulo("Física Universitaria")
    segundo_intento = bib.prestar_por_titulo("Física Universitaria")

    assert primer_intento is True
    assert segundo_intento is False
    assert libro._disponible is False


def test_lista_disponibles_tras_prestar_uno() -> None:
    bib = Biblioteca()
    libro1 = Libro("Cálculo de una Variable", "James Stewart", 2012)
    libro2 = Libro("Física Universitaria", "Young y Freedman", 2018)
    bib.agregar_libro(libro1)
    bib.agregar_libro(libro2)

    assert bib.prestar_por_titulo("Cálculo de una Variable") is True

    disponibles = bib.listar_disponibles()

    assert libro1 not in disponibles
    assert disponibles == [libro2]
    assert len(disponibles) == 1