class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
    
    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre

    @property
    def edad(self):
        return self._edad
    @edad.setter
    def edad(self, edad):
        self._edad = edad

    def __add__(self, otro):
        return f'{self.nombre} {otro.nombre}'
    
    def __sub__(self, otro):
        return self._edad - otro.edad

persona1 = Persona('Juan', 28)
persona2 = Persona('Carlos', 20)

# persona1.__add__(persona2)
print(persona1 + persona2)
print(persona1 - persona2)