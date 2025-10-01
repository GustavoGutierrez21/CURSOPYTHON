from DispositivoEntrada import DispositivoEntrada


class Raton(DispositivoEntrada):
    contadorRatones = 0

    def __init__(self, tipoEntrada, marca):
        Raton.contadorRatones += 1
        self._idRaton = Raton.contadorRatones
        super().__init__(tipoEntrada, marca)
    
    @property
    def idRaton(self):
        return self._idRaton
    @idRaton.setter
    def idRaton(self, idRaton):
        self._idRaton = idRaton
    
    def __str__(self):
        return f'Id: {self._idRaton}, TipoEntrada: {self.tipoEntrada}, Marca: {self.marca}'

if __name__ == '__main__':
    raton1 = Raton('HP', 'USB')
    print(raton1)
    raton2 = Raton('Acer', 'Bluetooth')
    print(raton2)