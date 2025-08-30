from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensaje):
        pass

class NotificadorEmail(Notificador):
    def enviar(self, mensaje):
        print(f"Enviando email: {mensaje}")

class NotificadorDecorator(Notificador):
    def __init__(self, notificador):
        self.notificador = notificador

    def enviar(self, mensaje):
        self.notificador.enviar(mensaje)

class NotificadorSMS(NotificadorDecorator):
    def enviar(self, mensaje):
        super().enviar(mensaje)
        print(f"Enviando SMS: {mensaje}")

class NotificadorPush(NotificadorDecorator):
    def enviar(self, mensaje):
        super().enviar(mensaje)
        print(f"Enviando notificación Push: {mensaje}")

notificador = NotificadorPush(NotificadorSMS(NotificadorEmail()))
notificador.enviar("Tu pedido ya fue enviado")
