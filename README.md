# Microservicio de cclculo de factorial

este microservicio desarrollado con Flask recibe un numero por url y devuelve un json con
- el número recibido.
- su factorial.
- una etiqueta que indica si el factorial es **par** o **impar**.

## Ejemplo
Petición:

GET /factorial/5

Respuesta:
```
json
{
  "numero_recibido": 5,
  "factorial": 120,
  "etiqueta": "par"
}
```

# RESPUESTA PREGUNTA DE ANALISIS
si el microservicio necesitara comunicarse con otro servicio que almacena el historial de cálculos en una base de datos externa el diseño se modificaría de la siguiente manera

separacion de responsabilidades
- el microservicio actual seguiria siendo responsable del calcul
- el nuevo servicio manejaria el almacenamiento por ejemplo, en mysql o mongodb.

comunicación entre servicios:
- el microservicio de calculo enviaría una petición HTTP (POST) al servicio de historial con los datos del calculo (numero, factorial, etiqueta).
- se podría usar requests.post() para enviar el JSON.

Ejemplo de integración:
```
import requests

data = {
    "numero": num,
    "factorial": fact,
    "etiqueta": etiqueta
}

requests.post("http://servicio-historial:5001/historial", json=data)
```
