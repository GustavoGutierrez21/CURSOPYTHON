class MiClase:
    variableClase = 'Valor variable clase'

    def __init__(self, variableInstancia):
        self._variableInstancia = variableInstancia
    
    @property
    def variableInstancia(self):
        return self._variableInstancia

    # Método estático (no puede acceder a las variables de instancia ya que no se puede crear objetos aún) tampoco recibe nada
    @staticmethod
    def metodoEstatico():
        print(MiClase.variableClase)    # Se debe poner la clase, no directamente

    # Método de clase, apunta a la misma clase para obtener las varaibles de clase
    @classmethod
    def metodoClase(cls):
        print(cls.variableClase)

    def metodoInstancia(self):
        self.metodoClase()
        self.metodoEstatico()
        print(self.variableClase)
        print(self.variableInstancia)

# MiClase.metodoEstatico()
# MiClase.metodoClase()

miObjeto1 = MiClase('Valor variable instancia')
miObjeto1.metodoClase()
miObjeto1.metodoEstatico()
miObjeto1.metodoInstancia()