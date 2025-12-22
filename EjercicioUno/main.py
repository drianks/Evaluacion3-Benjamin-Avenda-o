from SistemaNotificaciones import SistemaNotificaciones
from NotificacionCorreo import NotificacionCorreo
from NotificacionTelefono import NotificacionTelefono
from NotificacionApp import NotificacionApp

sistema = SistemaNotificaciones()

while True:
        print("\n===== SISTEMA DE NOTIFICACIONES =====")
        print("1. Registrar correo")
        print("2. Registrar teléfono")
        print("3. Registrar app")
        print("4. Enviar mensaje")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            correo = input("Ingrese correo electrónico: ")
            sistema.registrar_destino(NotificacionCorreo(correo))

        elif opcion == "2":
            telefono = input("Ingrese número de teléfono: ")
            sistema.registrar_destino(NotificacionTelefono(telefono))

        elif opcion == "3":
            token = input("Ingrese a la aplicación en su telefono: ")
            sistema.registrar_destino(NotificacionApp(token))

        elif opcion == "4":
            mensaje = input("Ingrese el mensaje a enviar: ")
            sistema.enviar_mensaje(mensaje)

        elif opcion == "5":
            print("Saliendo de su sistema de notificaciones.")
            break

        else:
            print("Opción no valida, intente nuevamente.")