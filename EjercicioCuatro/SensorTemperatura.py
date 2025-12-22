import random
from Sensor import Sensor

class SensorTemperatura(Sensor):
    def __init__(self, unidad):
        super().__init__("Temperatura")
        self.__unidad = unidad

    def leer(self):
        if self.__unidad == "C":
            valor = random.uniform(0, 40)
        else:
            valor = random.uniform(32, 104)

        valor_normalizado = self.normalizar(valor)
        self._lecturas.append(valor_normalizado)

    def normalizar(self, valor):
        if self.__unidad == "F":
            return (valor - 32) * 5 / 9
        return valor
