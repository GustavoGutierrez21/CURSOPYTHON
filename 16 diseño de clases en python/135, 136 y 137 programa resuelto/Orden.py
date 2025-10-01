from Producto import Producto

class Orden:
    contadorOrden = 0

    def __init__(self, productos):
        Orden.contadorOrden += 1
        self._idOrden = Orden.contadorOrden
        self._productos = list(productos)
    
    @property
    def idOrden(self):
        return self._idOrden
    @idOrden.setter
    def idOrden(self, idOrden):
        self._idOrden = idOrden
    
    @property
    def productos(self):
        return self._productos
    @productos.setter
    def productos(self, productos):
        self._productos = productos
    
    def agregarProducto(self, producto):
        self._productos.append(producto)
    
    def calcularTotal(self):
        total = 0
        for producto in self._productos:
            total += producto.precio
        return total
    
    def __str__(self):
        productos_str = ''
        for producto in self._productos:
            productos_str += producto.__str__() + '|'
        return f'Orden: {self._idOrden}, \nProductos: {productos_str}'

if __name__ == '__main__':
    producto1 = Producto('Camisa', 100.00)
    producto2 = Producto('Pantalón', 150.00)
    productos1 = [producto1, producto2]
    orden1 = Orden(productos1)
    print(orden1)
    orden2 = Orden(productos1)
    print(orden2)