from dominio.Pelicula import Pelicula
from servicio.CatalogoPeliculas import CatalogoPeliculas


opcion = None
while opcion != 4:
    try:
        print('Opciones:')
        print('1. Agregar película')
        print('2. Listar películas')
        print('3. Eliminar catalogo de películas')
        print('4. Salir')
        opcion = int(input('Escribe tu opción: '))

        if opcion == 1:
            pelicula = Pelicula(input('Proporciona la película: '))
            CatalogoPeliculas.agregarPelicula(pelicula)

        elif opcion == 2:
            CatalogoPeliculas.listarPeliculas()
        elif opcion == 3:
            CatalogoPeliculas.eliminar()
        elif opcion == 4:
            print('Salimos del programa...')
        else:
            print(f'Opción invalida: {opcion}\n')
    except Exception as e:
        print(f'Ocurrio un error: {e}')
        opcion = None