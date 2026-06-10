from datetime import datetime


class prestamos():
    def __init__(self, usuario, libro):
        self.usuario = usuario
        self.libro = libro
        self.fecha_prestamo = datetime.now()
        self.fecha_devolucion = None

    def registrar_prestamo(self):
        if self.libro.disponible:
            self.libro.disponible = False
            self.usuario.prestamos.append(self)
            return "Préstamo registrado exitosamente."
        else:
            return "El libro no está disponible para préstamo."

    def registrar_devolucion(self):
        self.fecha_devolucion = datetime.now()
        self.libro.disponible = True

    def mostrar_informacion(self):
        fecha_devolucion = self.fecha_devolucion if self.fecha_devolucion else "No devuelto"
        return (f"Usuario: {self.usuario.nombre}, "
                f"Libro: {self.libro.titulo}, "
                f"Fecha de préstamo: {self.fecha_prestamo}, "
                f"Fecha de devolución: {fecha_devolucion}")