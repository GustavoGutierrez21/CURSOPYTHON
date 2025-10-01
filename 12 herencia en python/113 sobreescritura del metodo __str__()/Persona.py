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

    # Metodos
    def __str__(self):  # Sobreescribiendo también en la padre hija
        return f'Persona:[Nombre: {self._nombre}, edad: {self._edad}]'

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
    # Metodos
    def __str__(self):
        return f'Empleado: [Sueldo: {self._sueldo}] {super().__str__()}'