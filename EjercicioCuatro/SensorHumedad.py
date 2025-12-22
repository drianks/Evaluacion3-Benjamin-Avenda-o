import random
from Sensor import Sensor

class SensorHumedad(Sensor):
    def __init__(self):
        super().__init__("Humedad")

    def leer(self):
        valor = random.uniform(-10, 110)
        if 0 <= valor <= 100:
            self._lecturas.append(valor)

    def normalizar(self, valor):
        return valor