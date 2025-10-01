# def listarTerminos(**kwards):   # Documentación viene para objetos
# def listarTerminos(nombre, *nombres, **terminos):   # Mandando varios argumentos
def listarTerminos(**terminos):
    for llave, valor in terminos.items():
        print(f'{llave}: {valor}')

listarTerminos(IDE='Integrated Developement Environment', PK='Primary Key')
listarTerminos(DBMS='Database Management System')
