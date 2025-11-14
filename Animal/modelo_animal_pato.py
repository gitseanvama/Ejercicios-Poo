from modelo_animal import Animal


class Pato(Animal):
    def __init__(self, nombre, edad, estado, dieta, tamaño, color, tipo_agua, plumaje, velocidad_vuelo):
        super().__init__(nombre, edad, estado, dieta, tamaño, color)
        self.tipo_agua = tipo_agua
        self.plumaje = plumaje
        self.velocidad_vuelo = velocidad_vuelo
        
    def respirar(self):
        print(f"{self.nombre} respira por sus pulmones")
        
    def cazar(self):
        print(f"{self.nombre} está cazando insectos y plantas acuáticas")
        
    def cambiar_profundidad(self):
        print(f"{self.nombre} está nadando en {self.tipo_agua} con su plumaje {self.plumaje}")
        
    def volar(self):
        print(f"{self.nombre} está volando a {self.velocidad_vuelo} km/h")
        
  