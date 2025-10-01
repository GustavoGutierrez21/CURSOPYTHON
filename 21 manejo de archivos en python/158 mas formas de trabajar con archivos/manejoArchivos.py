try:
    archivo = open('prueba.txt', 'w', encoding='utf8')  # utf8 para leer acentos
    archivo.write('Agregamos información al archivo\n')
    archivo.write('Adiós')
except Exception as e:
    print(e)
finally:
    archivo.close()
    print('Fin del archivo')
    # archivo.write('nueva info')