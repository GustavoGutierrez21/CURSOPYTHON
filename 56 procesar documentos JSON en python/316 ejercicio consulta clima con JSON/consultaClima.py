import json
import urllib.request

peticion = urllib.request.Request(
    'http://globalmentoring.com.mx/api/clima.json',
    data=None,
    headers={
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36'
    }
)
respuesta = urllib.request.urlopen(peticion)
# print(respuesta)
cuerpoRespuesta = respuesta.read()
print(cuerpoRespuesta)
jsonRespuesta = json.loads(cuerpoRespuesta.decode('utf-8'))
# print(jsonRespuesta)

print(f'Descripción clima: {jsonRespuesta["clima"][0]["descripcion"]}')
print(f'Temperatura minima: {jsonRespuesta["principal"]["temp_min"]}')
print(f'Temperatura máxima: {jsonRespuesta["principal"]["temp_max"]}')