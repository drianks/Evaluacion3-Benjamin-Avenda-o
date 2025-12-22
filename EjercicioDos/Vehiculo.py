from abc import ABC, abstractmethod
import math

class Vehiculo(ABC):
    def __init__(self, patente, hora_entrada, hora_salida):
        self._patente = patente
        self._hora_entrada = hora_entrada
        self._hora_salida = hora_salida

    def get_patente(self):
        return self._patente

    def calcular_horas(self):
        minutos = self._hora_salida - self._hora_entrada
        return math.ceil(minutos / 60)

    def es_horario_punta(self):
        # Horario punta simulado: 08:00–10:00 y 18:00–20:00
        return (
            480 <= self._hora_entrada <= 600 or
            1080 <= self._hora_entrada <= 1200
        )

    @abstractmethod
    def calcular_cobro(self):
        pass

    @abstractmethod
    def tipo(self):
        pass

