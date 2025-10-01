# Un set no mantiene un orden y no permite valores duplicados ni modificarlos, pero si agregar y eliminar

planetas = {'Marte', 'Jupiter', 'Venus'}
print(planetas)

# Conocer el largo
print(len(planetas))

# Revisar si un elemento esta presente
print('Martes' in planetas) # Responde True o False si existe o no

# Agregar un elemento
planetas.add('Tierra')
print(planetas)

# No se puede duplicar elementos
planetas.add('Tierra')
print(planetas)

# Eliminar elemento posiblemente arrojando un error
planetas.remove('Tierra')
print(planetas)

# Eliminar un elemento sin arrojar error
planetas.discard('Jupiters')
print(planetas)

# Limpiar set
planetas.clear()
print(planetas)

# Eliminar el set
del planetas
# print(planetas)