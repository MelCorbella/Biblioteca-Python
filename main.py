from clases.libros import libros
from clases.usuarios import usuarios    
from clases.prestamos import prestamos


def registrar_libros():
    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor del libro: ")
    editorial = input("Ingrese la editorial del libro: ")
    año_publicacion = input("Ingrese el año de publicación del libro: ")
    return libros(titulo, autor, editorial, año_publicacion)

def registrar_usuarios():
    nombre = input("Ingrese el nombre del usuario: ")
    telefono = input("Ingrese el teléfono del usuario: ")
    mail = input("Ingrese el mail del usuario: ")
    return usuarios(nombre, telefono, mail) 

def registrar_prestamos(usuarios, libros):
    nombre_usuario = input("Ingrese el nombre del usuario: ")
    usuario = next((u for u in usuarios if u.nombre == nombre_usuario), None)
    if not usuario:
        print("Usuario no encontrado.")
        return
    
    titulo_libro = input("Ingrese el título del libro: ")
    libro = next((l for l in libros if l.titulo == titulo_libro and l.disponible), None)
    if not libro:
        print("Libro no encontrado.")
        return
    
    prestamo = prestamos(usuario, libro)
    resultado = prestamo.registrar_prestamo()
    print(resultado)

def registrar_devolucion(usuarios, libros):
    nombre_usuario = input("Ingrese el nombre del usuario: ")
    usuario = next((u for u in usuarios if u.nombre == nombre_usuario), None)
    if not usuario:
        print("Usuario no encontrado.")
        return
    
    titulo_libro = input("Ingrese el título del libro: ")
    prestamo = next((p for p in usuario.prestamos if p.libro.titulo == titulo_libro and not p.fecha_devolucion), None)
    if not prestamo:
        print("Préstamo no encontrado.")
        return      

    prestamo.registrar_devolucion()
    print("Devolución registrada exitosamente.")

def consultar_libros_disponibles(libros_list):
    print("\nLibros disponibles:")
    disponibles = False
    
    for libro in libros_list:
        if libro.disponible:
            print(f"- {libro.titulo} por {libro.autor}")
            disponibles = True
    
    if not disponibles:
        print("No hay libros disponibles.")

def mostrar_menu():
    print("\n Bienvenido al Menú de la Biblioteca, elige una opción:")
    print("1. Registrar libro")
    print("2. Registrar usuario")
    print("3. Registrar préstamo")
    print("4. Registrar devolución")
    print("5. Consultar libros disponibles")
    print("6. Mostrar información de usuarios")
    print("7. Mostrar información de libros")
    print("8. Salir")

def main():
    libros_list = []
    usuarios_list = []
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            libro = registrar_libros()
            libros_list.append(libro)
            print("Libro registrado exitosamente.")
        
        elif opcion == '2':
            usuario = registrar_usuarios()
            usuarios_list.append(usuario)
            print("Usuario registrado exitosamente.")
        
        elif opcion == '3':
            registrar_prestamos(usuarios_list, libros_list)
        
        elif opcion == '4':
            registrar_devolucion(usuarios_list, libros_list)
        
        elif opcion == '5':
            consultar_libros_disponibles(libros_list)
        
        elif opcion == '6':
            for usuario in usuarios_list:
                print(usuario.mostrar_informacion())
                for prestamo in usuario.prestamos:
                    print(prestamo.mostrar_informacion())
            else:
                print("No hay usuarios registrados.")
        
        elif opcion == '7':
            for libro in libros_list:
                print(libro.mostrar_informacion())

        elif opcion == '8':
            print("Saliendo del programa.Gracias por usar la biblioteca.")
            break
        
        else:
            print("Opción no válida. Por favor, intente nuevamente.")

if __name__ == "__main__":
    main()
