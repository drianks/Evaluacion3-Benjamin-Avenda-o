from SistemaSensores import SistemaSensores
from SensorTemperatura import SensorTemperatura
from SensorHumedad import SensorHumedad
from SensorMovimiento import SensorMovimiento


sistema = SistemaSensores()
while True:
    print("\n===== SISTEMA DE SENSORES =====")
    print("1. Registrar sensor")
    print("2. Generar lecturas")
    print("3. Ver reporte")
    print("4. Salir")

    opcion = input("Seleccione opción: ")

    if opcion == "1":
        print("\nTipo de sensor:")
        print("1. Temperatura Celsius")
        print("2. Temperatura Fahrenheit")
        print("3. Humedad")
        print("4. Movimiento")

        tipo = input("Seleccione tipo: ")

        if tipo == "1":
            sistema.registrar_sensor(SensorTemperatura("C"))
        elif tipo == "2":
            sistema.registrar_sensor(SensorTemperatura("F"))
        elif tipo == "3":
            sistema.registrar_sensor(SensorHumedad())
        elif tipo == "4":
            sistema.registrar_sensor(SensorMovimiento())
        else:
            print("Opción inválida")

    elif opcion == "2":
        cantidad = int(input("¿Cuántas lecturas generar?: "))
        sistema.generar_lecturas(cantidad)
        print("Lecturas generadas")

    elif opcion == "3":
        sistema.reporte()

    elif opcion == "4":
        print("Saliendo del sistema")
        break

    else:
        print("Opción inválida")


