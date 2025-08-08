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
def show_library():
    if not library:
        print("\n Aun no hay libros registrados")
        return
    print("\n Lista de libros agregados:")
    for i, book in enumerate(library, 1):
        print(f'{i}- {book.title} de {book.author} ({book.year})')
def delete_book():
    if not library:
        print('No hay libros para eliminar')
        return
    title = input("Titulo del libro a eliminar: ").strip().lower()
    if not title:
        print("ERROR. Debe ingresar un titulo")
        return
    deletes=[book for book in library if book.title.lower() == title]
    if not deletes:
        print("No se ha encontrado el libro")
        return
    for book in deletes:
        library.remove(book)
        print(f"Se ha eliminado correctamente el libro: {book.title}")
while True:
    try:
        menu()
        option = input("ELige una opcion (1-4): ").strip()
        match option:
            case "1":
                add_book()
            case "2":
                show_library()
            case "3":
                delete_book()
            case "4":
                print("Gracias por usar el sistema, nos vemos pronto :) ")
                break
            case _:
                print("Opcion no valida, ingresa una opcion del 1 al 4")
    except Exception as e:
        print(f"ERROR. Lo sentimos ocurrio un error inesperado: {str(e)}")