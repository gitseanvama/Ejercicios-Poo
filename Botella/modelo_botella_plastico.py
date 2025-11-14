from modelo_botella import Botella  

class Botella_plastico(Botella):
    def __init__(self, capacidad=500, color="transparente", material="PET"):
        super().__init__()
        self.capacidad = capacidad  # mililitros de capacidad
        self.color = color
        self.material = material
        self.reciclable = True
    
    def __str__(self):
        return f"Botella de {self.capacidad}ml | Color: {self.color} | Material: {self.material}"

    def obtener_capacidad(self):
        return self.capacidad

    def cambiar_color(self, nuevo_color):
        self.color = nuevo_color

    def obtener_info(self):
        return f"Botella de {self.material} - Capacidad: {self.capacidad}ml - Color: {self.color}"

    def es_reciclable(self):
        return self.reciclable
    
    
