try:
    archivo = open('prueba.txt', 'w')   # Lee el archivo, si no existe lo crea, w de escritura
    archivo.write('Agregamos informacion al archivo\n')
    archivo.write('Adios')
except Exception as e:
    print(e)
finally:
    archivo.close()