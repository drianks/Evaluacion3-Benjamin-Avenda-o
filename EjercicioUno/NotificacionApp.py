from Notificacion import Notificacion

class NotificacionApp(Notificacion):
    def __init__(self, token):
        self.__token = token

    def get_destino(self):
        return self.__token

    def enviar(self, mensaje):
        if len(mensaje) > 0:
            print(f"Notificación App enviada a {self.__token}")
            return True
        return False

    def costo(self):
        return 0.02
