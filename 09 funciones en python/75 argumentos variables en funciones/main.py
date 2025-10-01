def listarNombres(*nombres):    # De manera interna python lo define como una tupla con *args
    for nombre in nombres:
        print(nombre)

listarNombres('Juan', 'Karla', 'Maria', 'Ernesto')
listarNombres('Laura', 'Carlos')