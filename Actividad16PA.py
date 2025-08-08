class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
library = []
def menu():
    print("1- Agregar Libro")
    print("2- Mostrar libros")
    print("3- Eliminar libro")
    print("4- Salir")

def add_book():
    try:
        title = input('Titulo: ').strip()
        if not title:
            print("ERROR. El titulo no puede estar vacio")
            return
        author = input("Autor: ").strip()
        if not author:
            print("ERROR. EL autor no puede estar vacio")
            return
        try:
            year = int(input('Año: '))
            if year < 0:
                print("ERROR. El año no puede ser negativo")
                return
        except ValueError:
            print("ERROR. El año debe ser un número.")
            return
        library.append(Book(title, author, year))
        print(f"Libro {title} de {author} ({year}) ha sido agregado exitosamente")
    except Exception as e:
        print(f"Error inesperado, lo sentimos. {str(e)}")