from abc import ABC, abstractmethod

class MedioPago(ABC):
    def __init__(self, nombre):
        self._nombre = nombre

    def get_nombre(self):
        return self._nombre

    @abstractmethod
    def procesar_pago(self, monto):
        pass