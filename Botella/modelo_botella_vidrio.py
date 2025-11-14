from modelo_botella import Botella  

class Botella_vidrio(Botella):
    def __init__(self, capacidad=500, color="transparente", material="vidrio"):
        super().__init__()
        self.capacidad = capacidad  
        self.color = color
        self.material = material
        self.reciclable = True
        self.fragil = True
        self.tratado = False  # indica si se ha modificado/tratado el vidrio
    
    def obtener_capacidad(self):
        return self.capacidad
    
    def cambiar_color(self, nuevo_color):
        # El cambio de color en vidrio suele ser un tratamiento; lo marcamos.
        self.color = nuevo_color
        self.tratado = True
    
    def obtener_info(self):
        reciclable = "si" if self.reciclable else "no"
        fragil = "fragil" if self.fragil else "resistente"
        tratado = "tratada" if self.tratado else "sin tratar"
        return f"Botella de {self.material} - Capacidad: {self.capacidad}ml - Color: {self.color} - Reciclable: {reciclable} - {fragil} - {tratado}"
    
    def es_reciclable(self):
        return self.reciclable
    
    def es_fragil(self):
        return self.fragil