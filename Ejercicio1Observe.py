from abc import ABC, abstractmethod

# Interfaz Observer
class Subscriber(ABC):
    @abstractmethod
    def update(self, news):
        pass

class NewsAgency:
    def __init__(self):
        self.subscribers = []
        self.latest_news = None

    def add_subscriber(self, subscriber):
        self.subscribers.append(subscriber)

    def notify_subscribers(self):
        for subscriber in self.subscribers:
            subscriber.update(self.latest_news)

    def publish_news(self, news):
        self.latest_news = news
        print(f"\nNueva noticia publicada: {news}")
        self.notify_subscribers()

class EmailSubscriber(Subscriber):
    def update(self, news):
        print(f"Notificación por correo: {news}")

class SMSSubscriber(Subscriber):
    def update(self, news):
        print(f"Notificación por SMS: {news}")

agency = NewsAgency()
agency.add_subscriber(EmailSubscriber())
agency.add_subscriber(SMSSubscriber())

agency.publish_news("Nuevo modelo de iPhone lanzado")
agency.publish_news("Se pronostica lluvia para mañana")
