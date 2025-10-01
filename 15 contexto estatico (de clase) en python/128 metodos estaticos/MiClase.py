class MiClase:
    variableClase = 'Valor variable clase'

    def __init__(self, variableInstancia):
        self._variableInstancia = variableInstancia
    
    @property
    def variableInstancia(self):
        return self._variableInstancia

    # Método estático (no puede acceder a las variables de instancia ya que no se puede crear objetos aún)
    @staticmethod
    def metodoEstatico():
        print(MiClase.variableClase)    # Se debe poner la clase, no directamente

MiClase.metodoEstatico()