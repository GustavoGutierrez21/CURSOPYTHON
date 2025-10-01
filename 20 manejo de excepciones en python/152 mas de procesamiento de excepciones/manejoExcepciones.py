resultado = None
try:
    a = int(input('Primer número: '))
    b = int(input('Segundo número: '))
    resultado = a/b

except ZeroDivisionError as  e:
    print(f'ZeroDivisionError - Ocurrio un error: {e}, {type(e)}')

except TypeError as e:
    print(f'TypeError - Ocurrio un error: {e}, {type(e)}')

except Exception as e:  # Debe ser el último si se pondran más
    print(f'Exception - Ocurrio un error: {e}, {type(e)}')

print(f'Resultado: {resultado}')
print('Continuamos...')