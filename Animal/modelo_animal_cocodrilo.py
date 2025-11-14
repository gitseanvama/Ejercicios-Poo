from modelo_animal import Animal

class Cocodrilo(Animal):
    def __init__(self, nombre, edad, estado, dieta, tamaño, color,  tipo_agua, longitud, peso, habitat):
        super().__init__(nombre, edad, estado, dieta, tamaño, color)
        self.tipo_agua = tipo_agua
        self.longitud = longitud        
        self.peso = peso               
        self.habitat = habitat        
        
    

    # Nuevas funciones
    def nadar(self):
        print(f"{self.nombre} nada sigilosamente en el {self.habitat}")

    def tomar_sol(self):
        print(f"{self.nombre} está tomando el sol para regular su temperatura")

    def rugir(self):
        print(f"{self.nombre} emite un rugido fuerte para marcar su territorio")
