from dataclasses import dataclass, field


@dataclass
class Cancion:
    titulo: str
    artista: str
    segundos: int = 180


@dataclass
class Playlist:
    nombre: str
    canciones: list[Cancion] = field(default_factory=list)

    def agregar(self, cancion):
        if cancion not in self.canciones:
            self.canciones.append(cancion)

    def duracion(self):
        return sum([c.segundos for c in self.canciones])


cancion = Cancion("Luna de papel", "Los Faroles", 200)
otra = Cancion("Luna de papel", "Los Faroles", 200)
print(cancion)
print(cancion == otra)

playlist = Playlist("Para estudiar")
playlist.agregar(cancion)
playlist.agregar(otra)
playlist.agregar(Cancion("Río abajo", "Marta Sol"))
print(len(playlist.canciones), playlist.duracion())
