from ManejoArchivos import ManejoArchivos


# with open('prueba.txt', 'r', encoding='utf8') as archivo:   # with de manera automatica abre y cierra el archivo (context manager)
with ManejoArchivos('prueba.txt') as archivo:
    print(archivo.read())