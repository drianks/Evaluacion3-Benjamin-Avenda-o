from MedioPago import MedioPago

class BilleteraDigital(MedioPago):
    def __init__(self, saldo):
        super().__init__("Billetera Digital")
        self.__saldo = saldo  # CLP

    def procesar_pago(self, monto):
        recargo = monto * 0.01
        total = monto + recargo

        if total <= self.__saldo:
            self.__saldo -= total
            return True, recargo
        else:
            print("Saldo insuficiente en Billetera Digital.")
            return False, 0