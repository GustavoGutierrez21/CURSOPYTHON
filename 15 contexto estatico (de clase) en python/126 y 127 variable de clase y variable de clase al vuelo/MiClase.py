class MiClase:
    variableClase = 'Valor variable clase'

    def __init__(self, variableInstancia):
        self._variableInstancia = variableInstancia
    
    @property
    def variableInstancia(self):
        return self._variableInstancia

print(MiClase.variableClase)

miClase = MiClase('Valor variable instancia')
print(miClase.variableInstancia)
print(miClase.variableClase)

MiClase.variableClase2 = 'Valor variable clase 2'   # Variable de clase al vuelo (en cualquier momento)

miClase2 = MiClase('Otro valor de variable instancia')
print(miClase2.variableInstancia)
print(miClase2.variableClase)

print(MiClase.variableClase2)
print(miClase.variableClase2)
print(miClase2.variableClase2)