edadAdulto = 18
edadPErsona = int(input('Proporcione tu edad: '))

if edadPErsona >= edadAdulto:
    print(f'La persona con edad {edadPErsona} es un adulto.')
else:
    print(f'La persona con edad {edadPErsona} es menor de edad.')