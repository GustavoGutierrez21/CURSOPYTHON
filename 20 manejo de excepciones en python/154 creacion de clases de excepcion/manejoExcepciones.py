from NumerosIdenticosException import NumerosIdenticosException


resultado = None
try:
    a = int(input('Primer número: '))
    b = int(input('Segundo número: '))
    if a == b:
        # raise NumerosIdenticosException('Números identicos')    # raise arroja una excepcion
        raise ValueError('error de valor')  # Mandar excepcion directo si una clase
    resultado = a/b

except ZeroDivisionError as  e:
    print(f'ZeroDivisionError - Ocurrio un error: {e}, {type(e)}')

except TypeError as e:
    print(f'TypeError - Ocurrio un error: {e}, {type(e)}')

except Exception as e:  # Debe ser el último si se pondran más
    print(f'Exception - Ocurrio un error: {e}, {type(e)}')

else:   # Se ejecuta si no salió ningún exception
    print('No se arrojo ninguna excepción.')

finally:    # Con o sin excepción se ejecuta
    print('Ejecución del bloque finally')

print(f'Resultado: {resultado}')
print('Continuamos...')