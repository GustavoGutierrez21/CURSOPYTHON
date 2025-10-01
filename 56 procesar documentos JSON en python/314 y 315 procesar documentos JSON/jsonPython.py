# Leer archivos json
# JSON = JavaScript Object Notation
import json
import urllib.request

peticion = urllib.request.Request(
    'http://globalmentoring.com.mx/api/personas.json',
    data=None,
    headers={
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36'
    }
)
respuesta = urllib.request.urlopen(peticion)
print(respuesta)

cuerpoRespuesta = respuesta.read()
print(cuerpoRespuesta)

# Procesamos la respuesta
jsonRespuesta = json.loads(cuerpoRespuesta.decode('utf-8'))
print(jsonRespuesta)

# Imprimir solo los nombres de las personas
# JSON se convierte a listas y diccionarios en python
for persona in jsonRespuesta['personas']:
    print(f'Persona: {persona["nombre"]} {persona["edad"]}')

# Accedemos a las variables independientes
print(f'Total de personas: {jsonRespuesta["total"]}')
print(f'Mensaje: {jsonRespuesta["mensaje"]}')