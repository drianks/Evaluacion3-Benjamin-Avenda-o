from Sensor import Sensor

class SistemaSensores:
    def __init__(self):
        self.__sensores = []

    def registrar_sensor(self, sensor):
        self.__sensores.append(sensor)
        print("Sensor registrado")

    def generar_lecturas(self, cantidad):
        for _ in range(cantidad):
            for sensor in self.__sensores:
                sensor.leer()

    def reporte(self):
        print("\nREPORTE CONSOLIDADO\n")

        for sensor in self.__sensores:
            lecturas = sensor.get_lecturas()

            if not lecturas:
                print(f"{sensor.get_nombre()}: sin lecturas")
                continue

            minimo = min(lecturas)
            maximo = max(lecturas)
            promedio = sum(lecturas) / len(lecturas)

            print(f"Sensor: {sensor.get_nombre()}")
            print(f"Lecturas: {len(lecturas)}")
            print(f"Mínimo: {minimo:.2f}")
            print(f"Máximo: {maximo:.2f}")
            print(f"Promedio: {promedio:.2f}\n")
