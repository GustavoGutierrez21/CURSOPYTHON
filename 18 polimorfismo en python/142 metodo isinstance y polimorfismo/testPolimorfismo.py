from Empleado import Empleado
from Gerente import Gerente


# De una misma función se puede mandar a llamar uno o varios objetos sin ser de la misma clase
def imprimirDetalles(objeto):
    # print(objeto)
    print(type(objeto))
    print(objeto.mostrarDetalles())
    if isinstance(objeto, Gerente): # Metodo que dice si el objeto es instancia de la clase
        print(objeto.departamento)

empleado = Empleado('Juan', 5000)
imprimirDetalles(empleado)

gerente = Gerente('Karla', 6000, 'Sistemas')
imprimirDetalles(gerente)