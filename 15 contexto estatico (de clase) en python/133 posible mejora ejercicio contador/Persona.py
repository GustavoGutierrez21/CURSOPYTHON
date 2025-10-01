class Persona:
    contadorPersonas = 0

    @classmethod
    def generarSiguienteValor(cls):
        cls.contadorPersonas += 1
        return cls.contadorPersonas

    def __init__(self, nombre, edad):
        self._idPersona = Persona.generarSiguienteValor()
        self._nombre = nombre
        self._edad = edad
    
    def __str__(self):
        return f'Persona[{self._idPersona} {self._nombre} {self._edad}]'

persona1 = Persona('Juan', 28)
print(persona1)
persona2 = Persona('Karla', 30)
print(persona2)
persona3 = Persona('Eduardo', 25)
print(persona3)
Persona.generarSiguienteValor()
persona4 = Persona('Maria', 35)
print(persona4)

print(f'Valor contador personas: {Persona.contadorPersonas}')