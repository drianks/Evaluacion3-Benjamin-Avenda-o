from abc import ABC, abstractmethod
import random

class Sensor(ABC):
    def __init__(self, nombre):
        self._nombre = nombre
        self._lecturas = []

    def get_nombre(self):
        return self._nombre

    def get_lecturas(self):
        return self._lecturas

    @abstractmethod
    def leer(self):
        pass

    @abstractmethod
    def normalizar(self, valor):
        pass
