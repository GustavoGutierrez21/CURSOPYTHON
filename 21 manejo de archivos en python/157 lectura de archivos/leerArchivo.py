# archivo = open('C:\\Users\\Gustavo\\Desktop\\Cursos\\Udemy\\Universidad Python\\Contenido\\21 manejo de archivos en python\\prueba.txt', 'r', encoding='utf8')
archivo = open('prueba.txt', 'r', encoding='utf8')
# print(archivo.read())

# Leer alguno caracteres
# print(archivo.read(5))
# print(archivo.read(3))

# Leer lineas completas
print(archivo.readline())
print(archivo.readline())