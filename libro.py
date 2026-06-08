class Libro:
    
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def mostrar_informacion(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")

    def leer(self):
        print(f"Estás leyendo el libro: {self.titulo} de {self.autor}")

libro1 = Libro("Dune", "Frank Herbert", 412)        
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

libro1.mostrar_informacion()
libro1.leer()

print("-------------------------------")

libro2.mostrar_informacion()
libro2.leer()