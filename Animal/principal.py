from modelo_animal import Animal
from modelo_animal_caballo import Caballo
from modelo_animal_cocodrilo import Cocodrilo
from modelo_animal_escarabajo import Escarabajo
from modelo_animal_pato import Pato
from modelo_animal_pez import Pez
from base_datos import BaseDatos

# --------------------------
# CREACIÓN DE INSTANCIAS
# --------------------------

caballo = Caballo("Relámpago", 7, "Saludable", "Herbívoro", "Grande", "Marrón", "Andaluz", 45, 480, 1.7, "Corto y brillante")
cocodrilo = Cocodrilo("Rocky", 12, "Agresivo", "Carnívoro", "Grande", "Verde", "Agua dulce", 4.5, 500, "Río Amazonas")
escarabajo = Escarabajo("Brillo", 1, "Activo", "Detritívoro", "Pequeño", "Negro", "Elytra dura", "Escarabajo rinoceronte", 2)
pato = Pato("Luna", 3, "Tranquilo", "Omnívoro", "Mediano", "Blanco", "Lago", "Suave", 80)
pez = Pez("Nemo", 2, "Activo", "Omnívoro", "Pequeño", "Naranja", "Payaso", "Agua salada")


# --------------------------
# LLAMADO DE MÉTODOS
# --------------------------

print("\n===== 🐴 CABALLO =====")
caballo.galopar()
caballo.relinchar()
caballo.trotar()

print("\n===== 🐊 COCODRILO =====")
cocodrilo.nadar()
cocodrilo.tomar_sol()

print("\n===== 🪲 ESCARABAJO =====")
escarabajo.moverse()
escarabajo.excavar()
escarabajo.alimentarse()
escarabajo.esconderse()

print("\n===== 🦆 PATO =====")
pato.volar()
pato.respirar()
pato.volar()

print("\n===== 🐟 PEZ =====")
pez.cambiar_profundidad()
pez.respirar()





def menu():
    bd = BaseDatos()

    while True:
        print("\n🐾 MENÚ DE ANIMALES 🐾")
        print("1. Agregar animal")
        print("2. Mostrar animales")
        print("3. Actualizar animal")
        print("4. Eliminar animal")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\nTipos disponibles: Caballo, Pez, Pato, Cocodrilo, Escarabajo")
            tipo = input("Ingrese el tipo de animal: ").strip().capitalize()
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            estado = input("Estado: ")
            dieta = input("Dieta: ")
            tamaño = input("Tamaño: ")
            color = input("Color: ")

            if tipo == "Caballo":
                raza = input("Raza: ")
                velocidad = input("Velocidad: ")
                peso = input("Peso: ")
                altura = input("Altura: ")
                pelaje = input("Pelaje: ")
                animal = Caballo(nombre, edad, estado, dieta, tamaño, color, raza, velocidad, peso, altura, pelaje)

            elif tipo == "Pez":
                tipo_pez = input("Tipo: ")
                tipo_agua = input("Tipo de agua: ")
                animal = Pez(nombre, edad, estado, dieta, tamaño, color, tipo_pez, tipo_agua)

            elif tipo == "Pato":
                tipo_agua = input("Tipo de agua: ")
                plumaje = input("Tipo de plumaje: ")
                velocidad_vuelo = input("Velocidad de vuelo: ")
                animal = Pato(nombre, edad, estado, dieta, tamaño, color, tipo_agua, plumaje, velocidad_vuelo)

            elif tipo == "Cocodrilo":
                tipo_agua = input("Tipo de agua: ")
                longitud = input("Longitud: ")
                peso = input("Peso: ")
                habitat = input("Hábitat: ")
                animal = Cocodrilo(nombre, edad, estado, dieta, tamaño, color, tipo_agua, longitud, peso, habitat)

            elif tipo == "Escarabajo":
                tipo_ala = input("Tipo de ala: ")
                especie = input("Especie: ")
                velocidad = input("Velocidad: ")
                animal = Escarabajo(nombre, edad, estado, dieta, tamaño, color, tipo_ala, especie, velocidad)

            else:
                print("❌ Tipo no reconocido.")
                continue

            bd.agregar_animal(animal)

        elif opcion == "2":
            bd.mostrar_animales()

        elif opcion == "3":
            bd.mostrar_animales()
            try:
                index = int(input("Ingrese el número del animal a actualizar: "))
                nuevo_nombre = input("Nuevo nombre (dejar vacío para no cambiar): ") or None
                nueva_edad = input("Nueva edad (dejar vacío para no cambiar): ") or None
                nuevo_color = input("Nuevo color (dejar vacío para no cambiar): ") or None
                bd.actualizar_animal(index, nuevo_nombre, nueva_edad, nuevo_color)
            except ValueError:
                print("❌ Entrada inválida.")

        elif opcion == "4":
            bd.mostrar_animales()
            try:
                index = int(input("Ingrese el número del animal a eliminar: "))
                bd.eliminar_animal(index)
            except ValueError:
                print("❌ Entrada inválida.")

        elif opcion == "5":
            print("\n🐍 ¡Gracias por usar el sistema de animales! 🐍\n")
            break

        else:
            print("❌ Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()