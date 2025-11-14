from modelo_vehiculo import Vehiculo

# Clase hija: Van
class Van(Vehiculo):
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible, espacio_carga, altura_techo, asientos_removibles, sistema_anclaje):
                super().__init__(modelo, color, motor, puertas, pasajeros, combustible)
                self.espacio_carga = espacio_carga
                self.altura_techo = altura_techo  # Nueva propiedad para la altura del techo
                self.asientos_removibles = asientos_removibles  # Indica si los asientos son removibles
                self.sistema_anclaje = sistema_anclaje  # Sistema de anclaje para carga

    def abrir_puerta_corrediza(self):
        print(f"La puerta corrediza de la {self.modelo} se ha abierto.")

    def configurar_asientos(self, modo):
        print(f"Configurando asientos de la {self.modelo} en modo: {modo}")
            
    def activar_sistema_anclaje(self):
        print(f"Sistema de anclaje de carga activado en la {self.modelo}")
            
    def ajustar_altura_techo(self, altura):
        self.altura_techo = altura
        print(f"Altura del techo ajustada a {altura} metros")