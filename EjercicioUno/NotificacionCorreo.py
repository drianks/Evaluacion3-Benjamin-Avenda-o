from Notificacion import Notificacion

class NotificacionCorreo(Notificacion):
    def __init__(self, correo):
        self.__correo = correo 

    def get_destino(self):
        return self.__correo

    def enviar(self, mensaje):
        if len(mensaje) > 0:
            print(f"Correo enviado a {self.__correo}")
            return True
        return False

    def costo(self):
        return 0.1