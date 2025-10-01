class Persona:
    # Atributos
    def __init__(self, nombre, apellido, edad, *valores, **terminos): #Referencia a si mismo, constructor en otros lados lo de __init__, solo dentro de la clase se usa, no necesariamente debe llamarse self, es el this en otros lados
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.valores = valores
        self.terminos = terminos
    
    # Metodos
    def mostrarDetalle(self):
        print(f'Persona: {self.nombre} {self.apellido} {self.edad}, {self.valores}, {self.terminos}')

persona1 = Persona('Juan', 'Perez', 28, '4455262', 2, 3, 5, m='manzana', p='pera')
persona1.mostrarDetalle()

persona2 = Persona('Karla', 'Gomez', 30)
persona2.mostrarDetalle()