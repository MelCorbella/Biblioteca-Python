class usuarios:
    def __init__(self, nombre, telefono, mail):
        self.nombre = nombre
        self.telefono = telefono
        self.mail = mail
        self.libros_prestados = []
        self.prestamos = []

    def actualizar_informacion(self, telefono=None, mail=None):
        if telefono is not None:
            self.telefono = telefono
        if mail is not None:
            self.mail = mail

    def registrar_prestamo(self, prestamo):
        self.prestamos.append(prestamo)
        self.libros_prestados.append(prestamo.libro)
    
    def mostrar_informacion(self):
        return f"Usuario: {self.nombre}, Teléfono: {self.telefono}, Mail: {self.mail}"
    