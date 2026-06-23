# Práctica Métodos 1
class Perro:
    def ladrar(self):
        print("Guau!")

mi_perro = Perro()
mi_perro.ladrar()

# Práctica Métodos 2
class Mago:
    def lanzar_hechizo(self):
        print("¡Abracadabra!")

merlin = Mago()
merlin.lanzar_hechizo()

# Práctica Métodos 3
class Alarma:
    def postergar(self, cantidad_minutos):
        print(f"La alarma ha sido pospuesta {cantidad_minutos} minutos")

mi_alarma = Alarma()
mi_alarma.postergar(10)

# Práctica Tipos de Métodos 1
class Mascota:
    @staticmethod
    def respirar():
        print("Inhalar... Exhalar")

Mascota.respirar()

# Práctica Tipos de Métodos 2
class Jugador:
    vivo = False  # Atributo de clase por defecto
    
    @classmethod
    def revivir(cls):
        cls.vivo = True

# Práctica Tipos de Métodos 3
class Personaje:
    def __init__(self, cantidad_flechas):
        self.cantidad_flechas = cantidad_flechas
        
    def lanzar_flecha(self):
        self.cantidad_flechas -= 1