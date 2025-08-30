from abc import ABC, abstractmethod

class Engine(ABC):
    @abstractmethod
    def start(self):
        pass

class Tire(ABC):
    @abstractmethod
    def roll(self):
        pass

class ElectricEngine(Engine):
    def start(self):
        return "Motor eléctrico encendido silenciosamente."

class GasolineEngine(Engine):
    def start(self):
        return "Motor de gasolina rugiendo al encender."

class ElectricTire(Tire):
    def roll(self):
        return "Llantas especiales para auto eléctrico rodando suavemente."

class GasolineTire(Tire):
    def roll(self):
        return "Llantas reforzadas para auto a gasolina rodando fuerte."

class CarFactory(ABC):
    @abstractmethod
    def create_engine(self):
        pass

    @abstractmethod
    def create_tire(self):
        pass

class ElectricCarFactory(CarFactory):
    def create_engine(self):
        return ElectricEngine()

    def create_tire(self):
        return ElectricTire()

class GasolineCarFactory(CarFactory):
    def create_engine(self):
        return GasolineEngine()

    def create_tire(self):
        return GasolineTire()

def build_car(factory: CarFactory):
    engine = factory.create_engine()
    tire = factory.create_tire()
    print(engine.start())
    print(tire.roll())

print("\n--- Auto Eléctrico ---")
build_car(ElectricCarFactory())

print("\n--- Auto a Gasolina ---")
build_car(GasolineCarFactory())
