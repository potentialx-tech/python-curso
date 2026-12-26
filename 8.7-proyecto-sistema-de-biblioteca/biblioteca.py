from dataclasses import dataclass, field


class ErrorDePrestamo(Exception):
    pass


@dataclass
class Libro:
    codigo: str
    titulo: str
    disponible: bool = True

    def __str__(self):
        estado = "disponible"
        if not self.disponible:
            estado = "prestado"
        return f"{self.codigo} · {self.titulo} · {estado}"


@dataclass
class Socio:
    nombre: str
    libros: list[Libro] = field(default_factory=list)


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.socios = {}

    def agregar_libro(self, libro):
        self.libros[libro.codigo] = libro

    def registrar(self, nombre):
        self.socios[nombre] = Socio(nombre)

    def prestar(self, codigo, nombre):
        libro = self.libros[codigo]
        socio = self.socios[nombre]
        if not libro.disponible:
            raise ErrorDePrestamo(f"{libro.titulo} ya está prestado")
        if len(socio.libros) >= 2:
            raise ErrorDePrestamo(f"{nombre} ya tiene 2 libros")
        libro.disponible = False
        socio.libros.append(libro)

    def devolver(self, codigo, nombre):
        libro = self.libros[codigo]
        self.socios[nombre].libros.remove(libro)
        libro.disponible = True

    def catalogo(self):
        for libro in self.libros.values():
            print(libro)


def intenta_prestar(biblioteca, codigo, nombre):
    try:
        biblioteca.prestar(codigo, nombre)
        print(f"Préstamo: {codigo} a {nombre}")
    except ErrorDePrestamo as error:
        print("No se pudo:", error)


biblioteca = Biblioteca()
biblioteca.agregar_libro(Libro("L1", "El faro del norte"))
biblioteca.agregar_libro(Libro("L2", "Mapas de agua"))
biblioteca.agregar_libro(Libro("L3", "La casa de brújulas"))
biblioteca.registrar("Ana")
biblioteca.registrar("Luis")
intenta_prestar(biblioteca, "L1", "Ana")
intenta_prestar(biblioteca, "L1", "Luis")
intenta_prestar(biblioteca, "L2", "Ana")
intenta_prestar(biblioteca, "L3", "Ana")
biblioteca.devolver("L1", "Ana")
intenta_prestar(biblioteca, "L1", "Luis")
biblioteca.catalogo()
