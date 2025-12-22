import random
from Sensor import Sensor

class SensorMovimiento(Sensor):
    def __init__(self):
        super().__init__("Movimiento")

    def leer(self):
        valor = random.choice([0, 1])
        self._lecturas.append(valor)

    def normalizar(self, valor):
        return valor