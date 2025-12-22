from Vehiculo import Vehiculo

class Auto(Vehiculo):
    def calcular_cobro(self):
        tarifa = 1000
        total = self.calcular_horas() * tarifa
        if self.es_horario_punta():
            total *= 1.2
        return total

    def tipo(self):
        return "Auto"