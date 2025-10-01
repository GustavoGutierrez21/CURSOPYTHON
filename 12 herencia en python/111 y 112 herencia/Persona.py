class Persona:
    # Atributos
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
    # Getter y setter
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

class Empleado(Persona):    # En parentesis decir la clase que hereda
    # Atributos
    def __init__(self, nombre, edad, sueldo):
        super().__init__(nombre, edad)  # Llama al constructor de la clase padre
        self._sueldo = sueldo
    # Getter y setter
    @property
    def sueldo(self):
        return self._sueldo
    @sueldo.setter
    def sueldo(self, sueldo):
        self._sueldo = sueldo

empleado1 = Empleado('Juan', 28, 5000)

print(empleado1.nombre)
print(empleado1.edad)
print(empleado1.sueldo)