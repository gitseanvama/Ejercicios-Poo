from modelo_animal import Animal

class Pez(Animal):
    def __init__(self,  nombre, edad, estado, dieta, tamaño, color, tipo, tipo_agua):
        super().__init__( nombre, edad, estado, dieta, tamaño, color)
        self.tipo = tipo
        self.tipo_agua = tipo_agua
        
        
    def respirar(self):
        print(f"{self.nombre} respira a través de sus branquias")
        
    def cazar(self):
        print(f"{self.nombre} está cazando peces más pequeños")
        
    def cambiar_profundidad(self):
        print(f"{self.nombre} está cambiando de profundidad en el {self.tipo_agua}")
        
        
       