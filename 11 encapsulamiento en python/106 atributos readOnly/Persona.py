# readOnly de solo lectura, no tendra set
class Persona:
    # Atributos
    def __init__(self, nombre, apellido, edad):
        self._nombre = nombre
        self.apellido = apellido
        self.edad = edad

    # Metodos
    #metodo get (obtener/recuperar)
    @property
    def nombre(self):
        return self._nombre
    
    # método set (colocar/modificar)
    # @nombre.setter
    # def nombre(self, nombre):
    #     self._nombre = nombre
    
    def mostrarDetalle(self):
        print(f'Persona: {self.__nombre} {self.apellido} {self.edad}')

persona1 = Persona('Juan', 'Perez', 28) # Creando objeto
print(persona1.nombre)  # Accediendo al metodo get
# persona1.nombre = 'Juan Carlos' # Accediendo al metodo set
print(persona1.nombre)