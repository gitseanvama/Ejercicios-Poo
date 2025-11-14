from modelo_animal import Animal

class Escarabajo(Animal):
    def __init__(self, nombre, edad, estado, dieta, tamaño, color, tipo_ala, especie, velocidad):
        super().__init__(nombre, edad, estado, dieta, tamaño, color)
        self.tipo_ala = tipo_ala      # Atributo nuevo
        self.especie = especie        # Atributo nuevo
        self.velocidad = velocidad    # Atributo nuevo

    def moverse(self):
        print(f"{self.nombre} vuela o se arrastra")

    # Nuevas funciones
    def excavar(self):
        print(f"{self.nombre} está excavando en la tierra")

    def alimentarse(self):
        print(f"{self.nombre} se alimenta de hojas y restos orgánicos")

    def esconderse(self):
        print(f"{self.nombre} se esconde bajo una piedra para protegerse")
