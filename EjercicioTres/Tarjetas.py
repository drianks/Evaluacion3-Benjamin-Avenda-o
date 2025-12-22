from MedioPago import MedioPago

class Tarjeta(MedioPago):
    def __init__(self, nombre):
        super().__init__(nombre)

class TarjetaDebito(Tarjeta):
    def __init__(self, saldo):
        super().__init__("Tarjeta Débito")
        self.__saldo = saldo  

    def procesar_pago(self, monto):
        if monto <= self.__saldo:
            self.__saldo -= monto
            return True, 0
        else:
            print("Saldo insuficiente en Tarjeta Débito.")
            return False, 0
        
class TarjetaCredito(Tarjeta):
    def __init__(self, cupo):
        super().__init__("Tarjeta Crédito")
        self.__cupo = cupo  

    def procesar_pago(self, monto):
        recargo = monto * 0.03
        total = monto + recargo

        if total <= self.__cupo:
            self.__cupo -= total
            return True, recargo
        else:
            print("Cupo insuficiente en Tarjeta Crédito.")
            return False, 0

class CuentaCorriente(MedioPago):
    LIMITE_MAXIMO = 500000 

    def __init__(self):
        super().__init__("Cuenta Corriente")
        self.__saldo_utilizado = 0

    def procesar_pago(self, monto):
        recargo = 1000  
        total = monto + recargo

        if self.__saldo_utilizado + total <= CuentaCorriente.LIMITE_MAXIMO:
            self.__saldo_utilizado += total
            return True, recargo
        else:
            print("Límite de Cuenta Corriente excedido ($500.000).")
            return False, 0