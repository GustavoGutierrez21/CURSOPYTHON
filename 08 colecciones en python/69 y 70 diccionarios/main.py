# dict(key, value)

diccionario = {
    'IDE': 'Integrated Development Environment',
    'OOP': 'Object Oriented Programming',
    'DBMS': 'Database Management System'
}
print(diccionario)

# Largo del diccionario
print(len(diccionario))

# Acceder a un elemento (key)
print(diccionario['IDE'])
# Otra forma de recuperar un elemento
print(diccionario.get('OOP'))

# Modificando elemento
diccionario['IDE'] = 'integrated development environment'
print(diccionario)

# recorres los elemento
for termino, valor in diccionario.items():  # Para que regrese keys y values
    print(termino, valor)

for termino in diccionario.keys():  # Para que regrese solo las keys
    print(termino)

for valor in diccionario.values():  # Para que regrese solo los values
    print(valor)

# comprobar existencia de un elemento
    print('IDE' in diccionario)

# Agregar un elemento
diccionario['PK'] = 'Primary Key'
print(diccionario)

# remover un elemento
diccionario.pop('DBMS')
print(diccionario)

# Limpiar diccionario
diccionario.clear()
print(diccionario)

# Eliminar un diccionario
del diccionario
# print(diccionario)