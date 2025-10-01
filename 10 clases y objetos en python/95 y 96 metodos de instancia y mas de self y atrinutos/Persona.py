class Persona:
    # Atributos
    def __init__(self, nombre, apellido, edad): #Referencia a si mismo, constructor en otros lados lo de __init__, solo dentro de la clase se usa, no necesariamente debe llamarse self, es el this en otros lados
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    
    # Metodos
    def mostrarDetalle(self):
        print(f'Persona: {self.nombre} {self.apellido} {self.edad}')

persona1 = Persona('Juan', 'Perez', 28)
persona1.mostrarDetalle()
persona1.telefono = '55441122'  # Solo se agrega a ese objeto porque no esta en la clase
print(persona1.telefono)

persona2 = Persona('Karla', 'Gomez', 30)
Persona.mostrarDetalle(persona2)
# print(persona1.telefono)