class Cancion:
    def __init__(self, titulo, artista):
        self.titulo = titulo
        self.artista = artista

    def __str__(self):
        return f"{self.titulo}, de {self.artista}"

    def __eq__(self, otra):
        mismo_titulo = self.titulo == otra.titulo
        return mismo_titulo and self.artista == otra.artista


class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    def agregar(self, cancion):
        if cancion in self.canciones:
            print(f"Ya está: {cancion}")
        else:
            self.canciones.append(cancion)

    def __len__(self):
        return len(self.canciones)

    def __str__(self):
        return f"{self.nombre}: {len(self)} canciones"


cancion = Cancion("Luna de papel", "Los Faroles")
print(cancion)
otra = Cancion("Luna de papel", "Los Faroles")
print(cancion == otra)

playlist = Playlist("Para estudiar")
playlist.agregar(cancion)
playlist.agregar(otra)
playlist.agregar(Cancion("Río abajo", "Marta Sol"))
print(len(playlist))
print(playlist)
