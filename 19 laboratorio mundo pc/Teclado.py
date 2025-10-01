from DispositivoEntrada import DispositivoEntrada


class Teclado(DispositivoEntrada):
    contadorTeclados = 0

    def __init__(self, tipoEntrada, marca):
        Teclado.contadorTeclados += 1
        self._idTeclado = Teclado.contadorTeclados
        super().__init__(tipoEntrada, marca)
    
    @property
    def idTeclado(self):
        return self._idTeclado
    
    @idTeclado.setter
    def idTeclado(self, idTeclado):
        self._idTeclado = idTeclado
    
    def __str__(self):
        return f'Id: {self._idTeclado}, TipoEntrada: {self._tipoEntrada}, Marca: {self._marca}'

if __name__ == '__main__':
    teclado1 = Teclado('HP', 'USB')
    print(teclado1)
    teclado2 = Teclado('Gamer', 'Bluetooth')
    print(teclado2)