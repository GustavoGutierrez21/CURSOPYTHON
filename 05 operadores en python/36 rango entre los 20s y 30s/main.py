edad = int(input('Introduce tu edad: '))

# veintes = edad >= 20 and edad < 30
# print(veintes)
# treintas = edad >= 30 and edad < 40
# print(treintas)

if (edad >= 20 and edad < 30) or (30 and edad < 40):
    print('Dentro de rango (20\'s) o (30\'s)')  # \' indica que es un caracter especial y no cierre la cadena
    # if veintes:
    #     print('Dentro de los 20\'s')
    # elif treintas:
    #     print('Dentro de los 30\'s')
    # else:
    #     print('Fuera de rango')
else:
    print("No esta dentro de rango de los 20's ni 30's")