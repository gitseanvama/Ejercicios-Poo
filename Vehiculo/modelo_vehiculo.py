class Vehiculo:
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.puertas = puertas
        self.pasajeros = pasajeros
        self.combustible = combustible

    def get_atributo1(self):
        return self.modelo
    
    def get_atributo2(self):
        return self.color

    def get_atributo3(self):
        return self.motor
    
    def get_atributo4(self):
        return self.puertas
    
    def get_atributo5(self):
        return self.pasajeros
    
    def get_atributo6(self):
        return self.combustible
    
    
    # Métodos de la clase 
    def arranque(self):
        print(f"{self.modelo} esta encendiendo el motor...")

    def apagado(self):
        print(f"{self.modelo} se ha apagado correctamente.")

    def aceleracion_frenado(self):
        print(f"{self.modelo} acelera y frena según la velocidad.")

    def sistema_direccion(self):
        print(f"{self.modelo} esta girando con su sistema de direccion.")

    def climatizacion(self):
        print(f"Activando el sistema de climatizacion de {self.modelo}.")

    def tipo_seguridad(self):
        print(f"{self.modelo} tiene airbags y frenos ABS.")

    def luces(self):
        print(f"Encendiendo las luces de {self.modelo}.")

    def sistema_ventanas(self):
        print(f"Abriendo o cerrando las ventanas de {self.modelo}.")

    def sistema_espejo(self):
        print(f"Ajustando los espejos del {self.modelo}.")


