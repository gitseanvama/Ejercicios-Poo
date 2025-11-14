class BaseDatos:
    def __init__(self):
        self.vehiculos = []  # lista para almacenar objetos Vehiculo y sus derivados

    def agregar(self, vehiculo):
        """Agrega un vehículo a la lista"""
        self.vehiculos.append(vehiculo)
        print(f"✅ Vehículo '{vehiculo.modelo}' agregado correctamente.")

    def mostrar(self):
        """Muestra todos los vehículos almacenados"""
        if not self.vehiculos:
            print("🚫 No hay vehículos registrados.")
        else:
            print("\n📋 Lista de vehículos:")
            for i, v in enumerate(self.vehiculos):
                print(f"{i}. {v.modelo} - {v.color} - Motor: {v.motor} - Pasajeros: {v.pasajeros}")

    def buscar(self, modelo):
        """Busca un vehículo por modelo"""
        for v in self.vehiculos:
            if v.modelo.lower() == modelo.lower():
                return v
        return None

    def actualizar(self, modelo, nuevo_color=None, nuevo_motor=None):
        """Actualiza color o motor del vehículo por modelo"""
        vehiculo = self.buscar(modelo)
        if vehiculo:
            if nuevo_color:
                vehiculo.color = nuevo_color
            if nuevo_motor:
                vehiculo.motor = nuevo_motor
            print(f"🔄 Vehículo '{modelo}' actualizado correctamente.")
        else:
            print(f"❌ Vehículo '{modelo}' no encontrado.")

    def eliminar(self, modelo):
        """Elimina un vehículo por modelo"""
        for i, v in enumerate(self.vehiculos):
            if v.modelo.lower() == modelo.lower():
                eliminado = self.vehiculos.pop(i)
                print(f"🗑️ Vehículo '{eliminado.modelo}' eliminado correctamente.")
                return
        print(f"❌ Vehículo '{modelo}' no encontrado.")
