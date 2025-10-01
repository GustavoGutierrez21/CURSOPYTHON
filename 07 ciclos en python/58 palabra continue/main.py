# for i in range(6):  # range da un rango para decir cuantos valores
#     if i % 2 == 0:
#         print(f'Valor: {i}')

for i in range(6):
    if i % 2 != 0:
        continue    # Para que no continue, se va a la siguiente iteración
    print(f'Valor: {i}')