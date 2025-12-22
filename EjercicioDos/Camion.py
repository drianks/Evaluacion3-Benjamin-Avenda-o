from Vehiculo import Vehiculo

class Camion(Vehiculo):
    def calcular_cobro(self):
        tarifa = 2000
        total = self.calcular_horas() * tarifa
        if self.es_horario_punta():
            total *= 1.3
        return total

    def tipo(self):
        return "Camión"