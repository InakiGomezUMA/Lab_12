class Libro:
    def __init__(self, titulo: str, autor: str, anio: int) -> None:
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self) -> bool:
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self) -> None:
        self._disponible = True

    def mostrar_info(self) -> str:
        estado = "Disponible" if self._disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}"


class Biblioteca:
    def __init__(self) -> None:
        self.libros: list[Libro] = []

    def agregar_libro(self, libro: Libro) -> None:
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo: str) -> Libro | None:
        for libro in self.libros:
            if libro.titulo == titulo:
                return libro
        return None

    def listar_disponibles(self) -> list[Libro]:
        return [libro for libro in self.libros if libro._disponible]

    def prestar_por_titulo(self, titulo: str) -> bool:
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        return libro.prestar()


def test_libro_encontrado() -> None:
    bib = Biblioteca()
    libro = Libro("Cálculo de una Variable", "James Stewart", 2012)
    bib.agregar_libro(libro)

    encontrado = bib.buscar_por_titulo("Cálculo de una Variable")
    assert encontrado is libro
    assert bib.buscar_por_titulo("Título Inexistente") is None


def test_prestamo_valido() -> None:
    bib = Biblioteca()
    libro = Libro("Álgebra Lineal y sus Aplicaciones", "David C. Lay", 2016)
    bib.agregar_libro(libro)

    resultado = bib.prestar_por_titulo("Álgebra Lineal y sus Aplicaciones")
    assert resultado is True
    assert libro._disponible is False
    assert libro not in bib.listar_disponibles()


def test_prestamo_repetido_o_inexistente() -> None:
    bib = Biblioteca()
    libro = Libro("Física Universitaria", "Young y Freedman", 2018)
    bib.agregar_libro(libro)

    assert bib.prestar_por_titulo("Física Universitaria") is True
    assert bib.prestar_por_titulo("Física Universitaria") is False
    assert bib.prestar_por_titulo("Mecánica Clásica") is False


if __name__ == "__main__":
    test_libro_encontrado()
    test_prestamo_valido()
    test_prestamo_repetido_o_inexistente()
    print("Todos los tests pasaron correctamente.")

    biblioteca = Biblioteca()
    libro1 = Libro("Cálculo de una Variable", "James Stewart", 2012)
    libro2 = Libro("Álgebra Lineal y sus Aplicaciones", "David C. Lay", 2016)
    libro3 = Libro("Física Universitaria", "Young y Freedman", 2018)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    libro_buscado = biblioteca.buscar_por_titulo("Álgebra Lineal y sus Aplicaciones")

    if libro_buscado is not None:
        print("Información inicial:", libro_buscado.mostrar_info())

        primer_prestamo = libro_buscado.prestar()
        print("Primer préstamo realizado:", primer_prestamo)
        print("Tras prestarlo:", libro_buscado.mostrar_info())

        segundo_prestamo = libro_buscado.prestar()
        print("Segundo préstamo realizado:", segundo_prestamo)
        print("Tras segundo intento:", libro_buscado.mostrar_info())

        libro_buscado.devolver()
        print("Tras devolverlo:", libro_buscado.mostrar_info())