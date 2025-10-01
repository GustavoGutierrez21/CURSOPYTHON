class Cubo:
    # Atributos
    def __init__(self, ancho, alto, profundo):
        self.ancho = ancho
        self.alto = alto
        self.profundo = profundo
    
    # Métodos
    def calcularVolumen(self):
        return self.ancho * self.alto * self.profundo

ancho = float(input('Proporcione el ancho: '))
alto = float(input('Proporcione el alto: '))
profundo = float(input('Proporcione el profundo: '))

cubo1 = Cubo(ancho, alto, profundo)
print(f'Volúmen cubo: {cubo1.calcularVolumen()}')