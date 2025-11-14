from modelo_botella_plastico import Botella_plastico
from modelo_botella_vidrio import Botella_vidrio
from modelo_botella import Botella
from modelo_base_datos import Base_Datos


# ******* CODIGO PRINCIPAL ********

botella = Botella()
b= botella.contener_liquidos()
a= botella.cierrehermetico()
print(a)
print(b)

# Crear instancia de Botella_plastico
botella_plastica = Botella_plastico()

# Usar métodos de la clase hija
capacidad = botella_plastica.contener_liquidos()
print(f"Capacidad botella plastica: {capacidad}")

reciclable = botella_plastica.es_reciclable()
print(f"Durabilidad del plastico: {reciclable}")

info = botella_plastica.obtener_info()
print(f"La informacion es : {info}")


# Crear instancia de Botella_vidrio
botella_vidrio = Botella_vidrio()

# Usar métodos de la clase hija
capacidad_vidrio = botella_vidrio.contener_liquidos()
print(f"Capacidad botella vidrio: {capacidad_vidrio}")

reciclable_vidrio = botella_vidrio.es_reciclable()
print(f"Durabilidad del vidrio: {reciclable_vidrio}")

info_vidrio = botella_vidrio.obtener_info()
print(f"La informacion es : {info_vidrio}")


def menu():
    print("===== MENU DE BOTELLAS =====")
    print("1. Agregar botella")
    print("2. Mostrar botellas")
    print("3. Actualizar botella")
    print("4. Eliminar botella")
    print("5. Salir")
    print("============================")

def main():
    datos = Base_Datos()

    while True:
        menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            capacidad = int(input("Capacidad (ml): "))
            color = input("Color: ")
            material = input("Material: ")
            botella = Botella_plastico(capacidad, color, material)
            datos.agregar_botella(botella)

        elif opcion == "2":
            datos.mostrar_botellas()
          

        elif opcion == "3":
            datos.mostrar_botellas()
            try:
                index = int(input("Ingrese el índice de la botella a actualizar: "))
                capacidad = int(input("Nueva capacidad (ml): "))
                color = input("Nuevo color: ")
                material = input("Nuevo material: ")
                nueva_botella = Botella_plastico(capacidad, color, material)
                datos.actualizar_botella(index, nueva_botella)
            except ValueError:
                print(" Entrada inválida.\n")

        elif opcion == "4":
            datos.mostrar_botellas()
            try:
                index = int(input("Ingrese el índice de la botella a eliminar: "))
                datos.eliminar_botella(index)
            except ValueError:
                print(" Entrada inválida.\n")

        elif opcion == "5":
            print(" Saliendo del programa..")
            break
        else:
            print(" Opción no válida, intenta de nuevo.\n")

if __name__ == "__main__":
    main()