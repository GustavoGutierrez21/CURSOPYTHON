class Vehiculo:
    # Atributos
    def __init__(self, color, ruedas):
        self._color = color
        self._ruedas = ruedas
    # Getter y setter
    @property
    def color(self):
        return self._color
    @color.setter
    def color(self, color):
        self._color = color

    @property
    def ruedas(self):
        return self._ruedas
    @ruedas.setter
    def ruedas(self, ruedas):
        self._ruedas = ruedas
    # Atributos
    def __str__(self):
        return f'Color: {self._color}, Ruedas: {self._ruedas}'
    
class Coche(Vehiculo):
    # Atributos
    def __init__(self, color, ruedas, velocidad):
        super().__init__(color, ruedas)
        self._velocidad = velocidad
    # Getter y setter
    @property
    def velocidad(self):
        return self._velocidad
    @velocidad.setter
    def velocidad(self, velocidad):
        self._velocidad = velocidad
    # Atributos
    def __str__(self):
        return f'{super().__str__()}, Velocidad (km/h): {self._velocidad}'
    
class Bicicleta(Vehiculo):
    # Atributos
    def __init__(self, color, ruedas, tipo):
        super().__init__(color, ruedas)
        self._tipo = tipo
    # Getter y setter
    @property
    def tipo(self):
        return self._tipo
    @tipo.setter
    def tipo(self, tipo):
        self._tipo = tipo
    # Metodos
    def __str__(self):
        return f'{super().__str__()}, Tipo: {self._tipo}'
    
vehiculo1 = Vehiculo('azul', 4)
print(vehiculo1)
# print(vehiculo1.color)
# print(vehiculo1.ruedas)

coche1 = Coche('verde', 4, 80)
print(coche1)
# print(coche1.velocidad)
# print(coche1.color)
# print(coche1.ruedas)

bicicleta1 = Bicicleta('negro', 2, 'montaña')
print(bicicleta1)
# print(bicicleta1.tipo)
# print(bicicleta1.color)
# print(bicicleta1.ruedas)