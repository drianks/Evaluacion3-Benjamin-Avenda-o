from Vehiculo import Vehiculo

class Moto(Vehiculo):
    def calcular_cobro(self):
        tarifa = 500
        total = self.calcular_horas() * tarifa
        if self.es_horario_punta():
            total *= 1.1
        return total

    def tipo(self):
        return "Moto"