from Notificacion import Notificacion

class SistemaNotificaciones:
    def __init__(self):
        self.__destinos = [] 

    def registrar_destino(self, destino):
        for d in self.__destinos:
            if d.get_destino() == destino.get_destino():
                print("Destino esta duplicado, no se registra.")
                return
        self.__destinos.append(destino)
        print("Destino registrado correctamente.")

    def enviar_mensaje(self, mensaje):
        if mensaje.strip() == "":
            print("No se permiten mensajes vacíos.")
            return

        exitosos = 0
        fallos = 0
        costo_total = 0.0

        for destino in self.__destinos:
            if destino.enviar(mensaje):
                exitosos += 1
            else:
                fallos += 1
            costo_total += destino.costo()

        print("\nRESUMEN DEL ENVÍO")
        print(f"Envíos exitosos: {exitosos}")
        print(f"Fallos: {fallos}")
        print(f"Costo total: ${costo_total:.2f}")