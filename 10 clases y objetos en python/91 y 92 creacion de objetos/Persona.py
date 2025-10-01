class Persona:
    def __init__(self, nombre, apellido, edad): #Referencia a si mismo, constructor en otros lados
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

persona1 = Persona('Juan', 'Perez', 28)
print(persona1.nombre)
print(persona1.apellido)
print(persona1.edad)

persona2 = Persona('Karla', 'Gomez', 30)
print(f'Objeto persona 2: {persona2.nombre} {persona2.apellido} {persona2.edad}')