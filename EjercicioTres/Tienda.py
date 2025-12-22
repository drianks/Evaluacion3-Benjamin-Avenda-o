from MedioPago import MedioPago

class Tienda:
    def __init__(self):
        self.__ventas = []

    def registrar_venta(self, venta):
        self.__ventas.append(venta)

    def generar_reporte(self):
        total = 0
        total_recargos = 0

        print("\nREPORTE FINAL")

        for v in self.__ventas:
            total += v.get_monto()
            total_recargos += v.get_recargo()
            print("Comprobante", v.get_comprobante())

        print(f"\nTotal recaudado: ${int(total):,} CLP")
        print(f"Total de recargos: ${int(total_recargos):,} CLP")