# Ejercicio 1 — Notificaciones multicanal (alertas) 
# Objetivo: 
# Una empresa necesita un sistema para enviar alertas a usuarios por distintos canales. 
# Se debe poder registrar múltiples destinos (por ejemplo: correo, teléfono, URL/token de aplicación) 
# y luego enviar un mismo mensaje por todos los canales registrados. 
# Requisitos: 
# • El sistema debe permitir programar nuevos destinos de notificación, evitando duplicados. 
# • Debe existir la opción de enviar un mensaje a todos los destinos registrados y obtener un 
# resumen con: 
# o Cantidad de envíos exitosos 
# o Cantidad de fallos 
# o Costo total del envío (cada canal tiene reglas de costo distintas) 
# • Deben aplicarse validaciones mínimas: 
# o No se permiten mensajes vacíos 
# o Sí un canal tiene restricciones (por ejemplo largo máximo), debe respetarse 
# • El programa debe incluir una ejecución de prueba que registre varios destinos y simule el 
# envío de 2 mensajes distintos mostrando el resumen.

from abc import ABC, abstractmethod
import random   

class Notificacion(ABC):

    @abstractmethod
    def enviar(self, mensaje):
        pass

    @abstractmethod
    def costo(self):
        pass

    @abstractmethod
    def get_destino(self):
        pass




