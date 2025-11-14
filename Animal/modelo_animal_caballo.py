from modelo_animal import Animal

class Caballo(Animal):
    def __init__(self, nombre, edad, estado, dieta, tamaño, color, raza, velocidad, peso, altura, pelaje):
        super().__init__(nombre, edad, estado, dieta, tamaño, color)
        self.raza = raza
        self.velocidad = velocidad
        self.peso = peso
        self.altura = altura
        self.pelaje = pelaje
            
    def galopar(self):
        print(f"{self.nombre} está galopando a {self.velocidad} km/h")
            
    def relinchar(self):
        print(f"{self.nombre} está relinchando fuertemente")
            
    def trotar(self):
        print(f"{self.nombre} está trotando suavemente")
            
    def descansar(self):
        print(f"{self.nombre} está descansando en el establo")
        
        
    