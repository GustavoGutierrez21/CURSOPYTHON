class Monitor:
    contadorMonitores = 0

    def __init__(self, marca, tamanio):
        Monitor.contadorMonitores += 1
        self._idMonitor = Monitor.contadorMonitores
        self._marca = marca
        self._tamanio = tamanio
    
    @property
    def idMonitor(self):
        return self._idMonitor
    @idMonitor.setter
    def idMonitor(self, idMonitor):
        self._idMonitor = idMonitor
    
    @property
    def marca(self):
        return self._marca
    @marca.setter
    def marca(self, marca):
        self._marca = marca
    
    @property
    def tamanio(self):
        return self._tamanio
    @tamanio.setter
    def tamanio(self, tamanio):
        self.tamanio = tamanio
    
    def __str__(self):
        return f'Id: {self._idMonitor}, Marca: {self._marca}, Tamaño: {self._tamanio}'

if __name__ == '__main__':
    monitor1 = Monitor('HP', 15)
    print(monitor1)
    monitor2 = Monitor('Acer', 27)
    print(monitor2)