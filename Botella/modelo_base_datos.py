class Base_Datos:
    def __init__(self):
        self.botellas = []
        

    def agregar_botella(self, botella):
        self.botellas.append(botella)
        print(" Botella agregada correctamente.")

    def mostrar_botellas(self):
        if not self.botellas:
            print(" No hay botellas registradas.")
        else:
            for i, botella in enumerate(self.botellas):
                print(f"{i}: {botella}")

    def actualizar_botella(self, index, nueva_botella):
        if 0 <= index < len(self.botellas):
            self.botellas[index] = nueva_botella
            print(" Botella actualizada con éxito.")
        else:
            print(" No se encontró la botella con ese índice.")

    def eliminar_botella(self, index):
        if 0 <= index < len(self.botellas):
            self.botellas.pop(index)
            print(" Botella eliminada correctamente.")
        else:
            print(" No se encontró la botella con ese índice.")

            
            
            
    