from MedioPago import MedioPago

class Venta:
    def __init__(self, id_venta, monto, medio, recargo):
        self.__id_venta = id_venta
        self.__monto = monto
        self.__medio = medio
        self.__recargo = recargo

    def get_monto(self):
        return self.__monto

    def get_recargo(self):
        return self.__recargo

    def get_comprobante(self):
        return (
            f"Venta {self.__id_venta} | "
            f"Medio: {self.__medio} | "
            f"Monto: ${self.__monto:,} CLP | "
            f"Recargo: ${int(self.__recargo):,} CLP"
        )