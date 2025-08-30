
class Icono:
    def __init__(self, nombre, archivo):
        self.nombre = nombre      
        self.archivo = archivo
    
    def mostrar(self, x, y):
        print(f"Mostrando icono {self.nombre} en ({x},{y}) desde {self.archivo}")

class FabricaIconos:
    _iconos = {}

    @staticmethod
    def obtener_icono(nombre, archivo):
        if nombre not in FabricaIconos._iconos:
            FabricaIconos._iconos[nombre] = Icono(nombre, archivo)
        return FabricaIconos._iconos[nombre]

icono_guardar = FabricaIconos.obtener_icono("guardar", "guardar.png")
icono_copiar = FabricaIconos.obtener_icono("copiar", "copiar.png")

iconos = [
    (icono_guardar, 10, 10),
    (icono_copiar, 20, 20),
    (icono_guardar, 30, 30),
]

for icono, x, y in iconos:
    icono.mostrar(x, y)