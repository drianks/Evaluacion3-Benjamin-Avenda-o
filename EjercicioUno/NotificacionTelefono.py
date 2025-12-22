from Notificacion import Notificacion

class NotificacionTelefono(Notificacion):
    def __init__(self, telefono):
        self.__telefono = telefono

    def get_destino(self):
        return self.__telefono

    def enviar(self, mensaje):
        if len(mensaje) > 0 and len(mensaje) <= 160:
            print(f"SMS enviado a {self.__telefono}")
            return True
        print(f"Error al enviar SMS a {self.__telefono}")
        return False

    def costo(self):
        return 0.5