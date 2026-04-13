class Cancion:
    def __init__(self, id: str = None, nombre: str = None, artista: str = None,
                 duracion: int = 0, anio_publicacion: str = None):
        self.id = id
        self.nombre = nombre
        self.artista = artista
        self.duracion = duracion  # En segundos
        self.anio_publicacion = anio_publicacion

    def registro_cancion(self) -> "Cancion":
        self.id = input("Ingrese id: ")
        self.nombre = input("Ingrese nombre: ")
        self.artista = input("Ingrese artista: ")
        self.duracion = int(input("Ingrese duración (segundos): "))
        self.anio_publicacion = input("Ingrese año de publicación: ")
        return Cancion(self.id, self.nombre, self.artista, self.duracion, self.anio_publicacion)

    # Getters y Setters
    def get_id(self): return self.id
    def set_id(self, id): self.id = id

    def get_nombre(self): return self.nombre
    def set_nombre(self, nombre): self.nombre = nombre

    def get_artista(self): return self.artista
    def set_artista(self, artista): self.artista = artista

    def get_duracion(self): return self.duracion
    def set_duracion(self, duracion): self.duracion = duracion

    def get_anio_publicacion(self): return self.anio_publicacion
    def set_anio_publicacion(self, anio): self.anio_publicacion = anio

    def __str__(self):
        return (f"Cancion{{id='{self.id}', nombre='{self.nombre}', "
                f"artista='{self.artista}', duracion={self.duracion}s, "
                f"año='{self.anio_publicacion}'}}")
