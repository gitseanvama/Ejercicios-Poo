class BaseDatos:
    def __init__(self):
        self.animales = []  # Lista que guarda los objetos de tipo Animal o sus hijos

    def agregar_animal(self, animal):
        self.animales.append(animal)
        print(f"\n {animal.nombre} ha sido agregado correctamente.\n")

    def mostrar_animales(self):
        if not self.animales:
            print("\n No hay animales registrados.\n")
        else:
            print("\n📋 Lista de animales registrados:\n")
            for i, a in enumerate(self.animales):
                print(f"{i}. {a.nombre} ({type(a).__name__}) - {a.color}, {a.edad} años, dieta: {a.dieta}")
            print()

    def eliminar_animal(self, index):
        if 0 <= index < len(self.animales):
            eliminado = self.animales.pop(index)
            print(f"\n {eliminado.nombre} ha sido eliminado.\n")
        else:
            print("\n Indice invalido, no se pudo eliminar.\n")

    def actualizar_animal(self, index, nuevo_nombre=None, nueva_edad=None, nuevo_color=None):
        if 0 <= index < len(self.animales):
            animal = self.animales[index]
            if nuevo_nombre:
                animal.nombre = nuevo_nombre
            if nueva_edad:
                animal.edad = nueva_edad
            if nuevo_color:
                animal.color = nuevo_color
            print(f"\n {animal.nombre} ha sido actualizado correctamente.\n")
        else:
            print("\n No se encontro el animal con ese indice.\n")
