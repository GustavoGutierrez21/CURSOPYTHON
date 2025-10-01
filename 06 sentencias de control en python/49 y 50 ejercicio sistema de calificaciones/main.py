calificacion = float(input('Proporcione una calificación entre 0 y 10: '))
nota = None

if 9 <= calificacion <= 10:
    nota = 'A'
elif 8 <= calificacion < 9:
    nota = 'B'
elif 7 <= calificacion < 8:
    nota = 'C'
elif 6 <= calificacion < 7:
    nota = 'D'
elif 0 <= calificacion < 6:
    nota = 'F'
else:
    nota = 'Valor incorrecto...'

print(nota)