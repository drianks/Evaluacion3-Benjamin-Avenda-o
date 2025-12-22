from MedioPago import MedioPago

class Transferencia(MedioPago):
    def __init__(self):
        super().__init__("Transferencia")

    def procesar_pago(self, monto):
        self.__monto = monto
        recargo = 500  
        return True, recargo