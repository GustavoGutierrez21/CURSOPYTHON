def sumarValores(*args):
    # pass    #Para poner cuando aun no poner el contenido
    resultado = 0
    for numero in args:
        resultado += numero
    return resultado

print(sumarValores(3, 5, 9, 4, 6))