from Auto import Auto
from Moto import Moto
from Camion import Camion
from Estacionamiento import Estacionamiento

def hora_a_minutos(hora_str):
    horas, minutos = map(int, hora_str.split(":"))
    return horas * 60 + minutos


estacionamiento = Estacionamiento()

while True:
    print("\n===== ESTACIONAMIENTO =====")
    print("1. Registrar estadía")
    print("2. Ver reporte")
    print("3. Cargar prueba automática (12 estadías)")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        patente = input("Ingrese patente: ")

        print("Tipo de vehículo:")
        print("1. Auto")
        print("2. Moto")
        print("3. Camión")
        tipo = input("Seleccione tipo: ")

        hora_entrada = input("Hora entrada (HH:MM): ")
        hora_salida = input("Hora salida (HH:MM): ")

        entrada = hora_a_minutos(hora_entrada)
        salida = hora_a_minutos(hora_salida)

        if salida <= entrada:
            print("La hora de salida debe ser mayor.")
            continue

        if tipo == "1":
            vehiculo = Auto(patente, entrada, salida)
        elif tipo == "2":
            vehiculo = Moto(patente, entrada, salida)
        elif tipo == "3":
            vehiculo = Camion(patente, entrada, salida)
        else:
            print("Tipo inválido.")
            continue

        estacionamiento.registrar_estadia(vehiculo)
        print("Estadía del vehiculo registrado.")

    elif opcion == "2":
        estacionamiento.generar_reporte()

    elif opcion == "3":
        datos = [
            Auto("AA1111", 480, 600),
            Moto("BB2222", 500, 620),
            Camion("CC3333", 540, 720),
            Auto("DD4444", 300, 450),
            Moto("EE5555", 700, 760),
            Camion("FF6666", 1080, 1200),
            Auto("GG7777", 800, 920),
            Moto("HH8888", 480, 540),
            Camion("II9999", 600, 780),
            Auto("JJ0000", 1000, 1140),
            Moto("KK1234", 200, 320),
            Auto("LL5678", 480, 510)
            ]
        for v in datos:
            estacionamiento.registrar_estadia(v)
        print("Prueba automática cargada.")

    elif opcion == "4":
        print("Saliendo del sistema.")
        break

    else:
        print("Opción inválida.")

