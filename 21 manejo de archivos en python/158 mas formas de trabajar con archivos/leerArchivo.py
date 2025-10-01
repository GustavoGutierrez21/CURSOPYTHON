# archivo = open('C:\\Users\\Gustavo\\Desktop\\Cursos\\Udemy\\Universidad Python\\Contenido\\21 manejo de archivos en python\\prueba.txt', 'r', encoding='utf8')
archivo = open('prueba.txt', 'r', encoding='utf8')
# print(archivo.read())

# Leer alguno caracteres
# print(archivo.read(5))
# print(archivo.read(3))

# Leer lineas completas
# print(archivo.readline())
# print(archivo.readline())

# Iterar el archivo
# for linea in archivo:
#     print(linea)

# leer lineas
# print(archivo.readlines())

# Acceder a una linea de la lista
# print(archivo.readlines()[2])

# Abrimos un nuevo archivo
# a - anexar información
archivo2 = open('copia.txt', 'a', encoding='utf8')
archivo2.write(archivo.read())

archivo.close()
archivo2.close()
print('Se ha terminado el proceso de leer y copiar archivos')