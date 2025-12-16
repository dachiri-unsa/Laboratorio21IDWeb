class Libro:
    def __init__(self, titulo, autor, anio):
        self._titulo = titulo
        self._autor = autor
        self._anio = anio
        self._disponible = True
    def prestar(self):
        if (self._disponible):
            self._disponible = False
            return True
        return False
    def devolver(self):
        if (not self._disponible):
            self._disponible = True
            return True
        return False
    @property
    def titulo(self): return self._titulo
    @property
    def autor(self): return self._autor
    @property
    def anio(self): return self._anio
    @property
    def disponible(self): return self._disponible
    @disponible.setter
    def disponible(self, nuevoValor):
        self._disponible = nuevoValor

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanio):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanio = tamanio
    def prestar(self):
        return True

class Biblioteca:
    def __init__(self):
        self.listaLibros = []
    def agregarLibro(self):
        print("¿Que tipo de libro desea agregar?")
        print("1. Agregar libro fisico.")
        print("2. Agregar libro digital")
        eleccion = input().strip()
        if (eleccion != "1" and eleccion != "2"): 
            print("Eleccion no valida")
            return
        titulo = input("Ingrese el nombre del libro: ").strip()
        autor = input("Ingrese el autor del libro: ").strip()
        anio = int(input("Ingrese el año del libro: "))
        match eleccion:
            case "1":
                libro = Libro(titulo, autor, anio)
            case "2":
                formato = input("Ingrese el formato del libro (PDF, EPUB) : ").strip()
                tamanio = float(input("Ingrese el tamaño del libro (en MB) : "))
                libro = LibroDigital(titulo, autor, anio, formato, tamanio)
        self.listaLibros.append(libro)
    def listarLibros(self):
        for libro in self.listaLibros:
            if (libro.disponible): si_no = "Si"
            else: si_no = "No"
            print(f"-Titulo: {libro.titulo} Disponible: {si_no}")
    def buscarPorAutor(self):
        autor = input("Ingrese el autor: ").strip()
        for libro in self.listaLibros:
            if (libro.autor == autor):
                if (libro.disponible): si_no = "Si"
                else: si_no = "No"
                print(f"-Titulo: {libro.titulo}, Autor: {libro.autor}, Disponible: {si_no}")
    def prestarLibro(self):
        nombre = input("Ingrese el titulo del libro: ")
        for libro in self.listaLibros:
            if (libro.titulo == nombre and libro.disponible):
                libro.disponible = False
                print("Se presto exitosamente.")
    def devolverLibro(self):
        nombre = input("Ingrese el titulo del libro: ")
        for libro in self.listaLibros:
            if (libro.titulo == nombre and not libro.disponible):
                libro.disponible = True
                print("Se devolvio exitosamente.")


print("Bienvenido a la biblioteca.\n")
biblioteca = Biblioteca()
while True:
    print("Seleccione una opcion: ")
    print("1.Agregar libro nuevo")
    print("2.Listar libros")
    print("3.Buscar por Autor.")
    print("4.Prestar libro")
    print("5.Devolver libros")
    print("0.Salir")
    eleccion = input().strip()
    match eleccion:
        case "1":
            biblioteca.agregarLibro()
        case "2":
            biblioteca.listarLibros()
        case "3":
            biblioteca.buscarPorAutor()
        case "4":
            biblioteca.prestarLibro()
        case "5":
            biblioteca.devolverLibro()
        case "0":
            break
        case _:
            print("Opcion no valida. Por favor volver a ingresar.")
print("Gracias por usar la biblioteca.")
