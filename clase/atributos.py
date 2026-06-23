# Práctica Atributos 1
class Casa:
    def __init__(self, color, cantidad_pisos):
        self.color = color
        self.cantidad_pisos = cantidad_pisos

casa_blanca = Casa("blanco", 4)

# Práctica Atributos 2
class Cubo:
    caras = 6  # Atributo de clase
    
    def __init__(self, color):
        self.color = color  # Atributo de instancia

cubo_rojo = Cubo("rojo")

# Práctica Atributos 3
class Personaje:
    real = False  # Atributo de clase
    
    def __init__(self, especie, magico, edad):
        self.especie = especie
        self.magico = magico
        self.edad = edad

harry_potter = Personaje("Humano", True, 17)