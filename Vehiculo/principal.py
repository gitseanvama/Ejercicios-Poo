from modelo_vehiculo_van import Van
from modelo_vehiculo_camion import Camion
from modelo_vehiculo_deportivo import CarroDeportivo
from modelo_vehiculo import Vehiculo
from modelo_base_datos import BaseDatos


# ******* CODIGO PRINCIPAL ********

# Crear instancia de Vehiculo
vehiculo1 = Vehiculo("2008","Azul","4000","4 puertas","5 pasajeros","diesel")
vehiculo1.arranque()
vehiculo1.climatizacion()
vehiculo1.sistema_direccion()
vehiculo1.sistema_espejo()
vehiculo1.sistema_ventanas()



vehiculo_van = Van("2015","blanca","1000","2","10 pasajeros","gasolina","","","","")
vehiculo_van.abrir_puerta_corrediza()

vehiculo_camion = Camion("2010","","","","","","","","")
vehiculo_camion.descargar()

vehiculo_deportivo = CarroDeportivo("2025","","","","","","","","")
vehiculo_deportivo.activar_modo_sport()




def menu():
    bd = BaseDatos()

    while True:
        print("\n===== MENU DE VEHICULOS =====")
        print("1. Agregar vehiculo")
        print("2. Mostrar vehiculos")
        print("3. Actualizar vehiculo")
        print("4. Eliminar vehiculo")
        print("5. Salir")
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            print("\n--- Tipos de vehiculo ---")
            print("a) Van")
            print("b) Camion")
            print("c) Carro Deportivo")
            tipo = input("Seleccione el tipo: ").lower()

            modelo = input("Modelo: ")
            color = input("Color: ")
            motor = input("Motor: ")
            puertas = int(input("Puertas: "))
            pasajeros = int(input("Pasajeros: "))
            combustible = input("Combustible: ")

            if tipo == "a":
                espacio_carga = input("Espacio de carga: ")
                altura_techo = float(input("Altura del techo (m): "))
                asientos_removibles = input("¿Asientos removibles? (si/no): ").lower() == "si"
                sistema_anclaje = input("Sistema de anclaje: ")
                vehiculo = Van(modelo, color, motor, puertas, pasajeros, combustible, 
                               espacio_carga, altura_techo, asientos_removibles, sistema_anclaje)

            elif tipo == "b":
                capacidad_carga = input("Capacidad de carga: ")
                ejes = int(input("Número de ejes: "))
                tipo_carga = input("Tipo de carga: ")
                vehiculo = Camion(modelo, color, motor, puertas, pasajeros, combustible, 
                                  capacidad_carga, ejes, tipo_carga)

            elif tipo == "c":
                velocidad_max = int(input("Velocidad máxima (km/h): "))
                transmision = input("Transmisión: ")
                aerodinamica = input("Aerodinámica: ")
                vehiculo = CarroDeportivo(modelo, color, motor, puertas, pasajeros, combustible, 
                                          velocidad_max, transmision, aerodinamica)
            else:
                print("Tipo de vehículo no válido.")
                continue

            bd.agregar(vehiculo)

        elif opcion == "2":
            bd.mostrar()

        elif opcion == "3":
            modelo = input("Ingrese el modelo del vehículo a actualizar: ")
            nuevo_color = input("Nuevo color (deje vacío si no desea cambiarlo): ")
            nuevo_motor = input("Nuevo motor (deje vacío si no desea cambiarlo): ")
            bd.actualizar(modelo, nuevo_color or None, nuevo_motor or None)

        elif opcion == "4":
            modelo = input("Ingrese el modelo del vehículo a eliminar: ")
            bd.eliminar(modelo)

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
