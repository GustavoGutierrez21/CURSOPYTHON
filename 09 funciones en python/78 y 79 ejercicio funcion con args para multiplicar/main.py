def multiplicarValores(*args):
    resultado = 1
    for numero in args:
        resultado *= numero
    return resultado

print(multiplicarValores(3, 5, 15, 3))