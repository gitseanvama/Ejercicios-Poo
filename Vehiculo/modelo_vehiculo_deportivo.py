from modelo_vehiculo import Vehiculo

# Clase hija: Carro deportivo

class CarroDeportivo(Vehiculo):
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible, velocidad_max, transmision, aerodinamica):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)
        self.velocidad_max = velocidad_max
        self.transmision = transmision
        self.aerodinamica = aerodinamica

    def activar_modo_sport(self):
        print(f"{self.modelo} activo el modo sport. A correr")

    def transmision(self):
     return "La transmision esta correcta"
 
    def aerodinamica(self):
        return "La aerodinamica esta activada para mejor rendimiento"

    