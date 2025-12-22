from Vehiculo import Vehiculo

class Estacionamiento:
    def __init__(self):
        self.__registros = []

    def registrar_estadia(self, vehiculo):
        self.__registros.append(vehiculo)

    def generar_reporte(self):
        total_recaudado = 0
        cobros = []
        conteo_tipos = {"Auto": 0, "Moto": 0, "Camión": 0}

        for v in self.__registros:
            cobro = v.calcular_cobro()
            total_recaudado += cobro
            cobros.append(cobro)
            conteo_tipos[v.tipo()] += 1

        cobros.sort(reverse=True)

        print("\nREPORTE FINAL")
        print(f"Total recaudado: ${int(total_recaudado)}")
        print(f"Top 3 cobros más altos: {cobros[:3]}")
        print("Cantidad de vehículos por tipo:")
        for tipo, cantidad in conteo_tipos.items():
            print(f" - {tipo}: {cantidad}")