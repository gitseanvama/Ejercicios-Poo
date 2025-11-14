class Botella:
    def _init_(self, material, capacidad, forma, diseno, tapa, grabados):
        self.atributo1 = material
        self.atributo2 = capacidad
        self.atributo3 = forma
        self.atributo4 = diseno
        self.atributo5 = tapa
        self.atributo6 = grabados

    def get_atributo1(self):
        return self.atributo1
    
    def get_atributo2(self, nuevo_dato):
        self.atributo2 = nuevo_dato
        
    def get_atributo3(self):
        return self.atributo3
    
    def get_atributo4(self):
        self.atributo4
    
    def get_atributo5(self):
        self.atributo5
        
    def get_atributo6(self):
        self.atributo6
    
    
        
    def contener_liquidos(self):
        return "Los liquidos estan contenidos"
    
    def facilicitarelvertido(self):
        return "hola2"
    
    def cierrehermetico(self):
        return "hola3"
    
    def transporte(self):
        return "hola4"
    
    def manejo(self):
        return "hola5"
    
    def compatibilidad(self):
        return "hola6"
    
    def reutilizacion(self):
        if self.atributo1.lower() in ["vidrio", "metal", "plastico_reutilizable"]:
            return "Esta botella es reutilizable"
        else:
            return "Esta botella es de un solo uso"
    
    def transparencia(self):
        return "Transparente" if self.atributo1 == "vidrio" else "Opaco"
    
    