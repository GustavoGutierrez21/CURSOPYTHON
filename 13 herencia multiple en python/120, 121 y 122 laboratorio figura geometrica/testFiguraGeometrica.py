from Cuadrado import Cuadrado
from Rectangulo import Rectangulo

cuadrado1 = Cuadrado(5, 'rojo')
print(f'Cálculo del área cuadrado: {cuadrado1.calcularArea()}')
print(cuadrado1)

rectangulo1 = Rectangulo(5, 8, 'azul')
print(f'Cálculo del área rectangulo: {rectangulo1.calcularArea()}')
print(rectangulo1)