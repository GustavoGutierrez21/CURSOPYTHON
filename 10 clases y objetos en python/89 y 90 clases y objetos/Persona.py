class Persona:
    def __init__(self): #Referencia a si mismo, constructor en otros lados
        self.nombre = 'Juan'
        self.apellido = 'Perez'
        self.edad = 28

persona1 = Persona()
print(persona1.nombre)
print(persona1.apellido)
print(persona1.edad)