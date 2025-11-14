from modelo_vehiculo import Vehiculo

# Clase hija: Camión
class Camion(Vehiculo):
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible, capacidad_carga, ejes, tipo_carga):
        super().__init__(modelo, color, motor, puertas, pasajeros, combustible)
        self.capacidad_carga = capacidad_carga
        self.ejes = ejes
        self.tipo_carga = tipo_carga
        
    def descargar(self):
        print(f"El camion {self.modelo} esta descargando su carga.")
        
    def activar_freno_motor(self):
        print(f"Activando freno de motor del camión {self.modelo}")

    def verificar_ejes(self):
        print(f"El camión {self.modelo} tiene {self.ejes} ejes")
        
    def mostrar_tipo_carga(self):
        """Muestra por pantalla el tipo de carga del camión."""
        print(f"El camión {self.modelo} transporta: {self.tipo_carga}")