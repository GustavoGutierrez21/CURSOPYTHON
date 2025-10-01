from Persona import Persona

print('Creación de objetos'.center(30, '-'))    #Centra, dice el número de caracteres y complementa los caracteres con el caracter indicado
persona1 = Persona('Karla', 'Gomez', 30)
persona1.mostrarDetalle()

print('Eliminación de objetos'.center(30, '-'))
del persona1