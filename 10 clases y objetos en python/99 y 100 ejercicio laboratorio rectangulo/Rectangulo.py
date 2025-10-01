class Rectangulo:
    # Atributos
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    # Metodos
    def calcularArea(self):
        return self.base * self.altura

base = float(input('Proporciona la base: '))
altura = float(input('Proporciona la altura: '))

rectangulo1 = Rectangulo(base, altura)
print(f'Áreak rectángulo: {rectangulo1.calcularArea()}')

base = float(input('Proporciona la base: '))
altura = float(input('Proporciona la altura: '))

rectangulo2 = Rectangulo(base, altura)
print(f'Áreak rectángulo: {rectangulo2.calcularArea()}')