from Monitor import Monitor
from Raton import Raton
from Teclado import Teclado


class Computadora:
    contadorComputadoras = 0

    def __init__(self, nombre, monitor, teclado, raton):
        Computadora.contadorComputadoras += 1
        self._idComputadora = Computadora.contadorComputadoras
        self._nombre = nombre
        self._monitor = monitor
        self._teclado = teclado
        self._raton = raton
    
    @property
    def idComputadora(self):
        return self._idComputadora
    @idComputadora.setter
    def idComputadora(self, idComputadora):
        self._idComputadora = idComputadora
    
    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre
    
    def __str__(self):
        return f'''
        {self._nombre}: {self._idComputadora}
        Monitor: {self._monitor}
        Teclado: {self._teclado}
        Ratón: {self._raton}
        '''

if __name__ == '__main__':
    monitor1 = Monitor('HP', 15)
    teclado1 = Teclado('HP', 'USB')
    raton1 = Raton('HP', 'USB')
    computadora1 = Computadora('HP', monitor1, teclado1, raton1)
    print(computadora1)

    monitor2 = Monitor('Acer', 27)
    teclado2 = Teclado('Acer', 'Bluetooth')
    raton2 = Raton('Acer', 'Bluetooth')
    computadora2 = Computadora('Acer', monitor2, teclado2, raton2)
    print(computadora2)