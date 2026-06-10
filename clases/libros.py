class libros():
    def __init__(self, titulo, autor, editorial, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_publicacion = año_publicacion
        self.disponible = True

    def actualizar_disponibilidad(self, disponible):    
        estado = "Disponible" if self.disponible else "Prestado"
        return(f"El libro '{self.titulo}' ahora está {estado}.")

    def mostrar_informacion(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Editorial: {self.editorial}")
        print(f"Año de Publicación: {self.año_publicacion}")
        print(f"Disponible: {self.disponible}")

