# def sumar(a:int = 0, b:int = 0) -> int: # -> y : solo es un indicio del tipo de dato que regresara, pero no obligatoria que si debe ser ese
def sumar(a = 0, b = 0):
    return a + b

resultado = sumar()
print(f'Resultado de la suma: {resultado}')
print(f'Resultado de la suma: {sumar(5, 3)}')