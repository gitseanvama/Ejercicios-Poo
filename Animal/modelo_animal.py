class Animal:
    def __init__(self, nombre, edad, estado, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.estado = estado
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    def moverse(self):
        print(f"{self.nombre} se está moviendo.")

    def comunicarse(self):
        print(f"{self.nombre} está emitiendo sonidos.")

    def reproducirse(self):
        print(f"{self.nombre} se está reproduciendo.")

    def alimentarse(self):
        print(f"{self.nombre} está comiendo {self.dieta}.")

    def descansar(self):
        print(f"{self.nombre} está descansando.")

    def dormir(self):
        print(f"{self.nombre} está durmiendo.")

    def interactuar(self):
        print(f"{self.nombre} está interactuando con otros animales.")