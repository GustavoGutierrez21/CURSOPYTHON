# Definir una tupla
frutas = ('Naranja', 'Platano', 'Guayaba')
# Si solo va a tener un elemento se define: frutas = ('Naranja',) para no hacerlo string

# saber el largo de una tupla
print(len(frutas))
print(frutas)

# Acceder a un elemento
print(frutas[0])

# Navegacion inversa
print(frutas[-1])

# Acceder un rango de valores
print(frutas[0:2])  # Sin incluir el último indice

# Recorrer elemento
for fruta in frutas:
    print(fruta, end=' ')   # Con end en vez de terminar con salto de linea, tu dices en que termina

# Cambiar valor de tupla
# frutas[0] = 'Pera'
frutasLista = list(frutas)   # list convierte en lista la tupla
frutasLista[0] = 'Pera'
frutas = tuple(frutasLista) # list convierte en tupla la lista
print('\n',frutas)

# Eliminar la tupla
del frutas
# print(frutas)