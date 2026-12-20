# API de prueba con FastAPI

API sencilla para probar un despliegue en Vercel. No requiere API keys ni bases de datos.

## Ejecutar localmente

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Abre http://127.0.0.1:8000/docs para probar los endpoints.

## Desplegar en Vercel

1. Crea un repositorio en GitHub y sube los archivos de este proyecto a la raíz.
2. Ingresa a https://vercel.com/new y conecta GitHub.
3. Importa el repositorio.
4. Usa el preset FastAPI y la carpeta raíz. Deja los demás ajustes por defecto.
5. Presiona Deploy.
6. Abre la URL de producción que te proporciona Vercel y añade /docs para probar la API.

## Endpoints

- GET /: comprueba el funcionamiento de la API.
- POST /chat: devuelve el mensaje recibido. Ejemplo de body:

```json
{"message": "Hola"}
```

- GET /docs: documentación interactiva de Swagger.
- GET /redoc: documentación ReDoc.

El endpoint no usa autenticación: es solo una demostración, sin información privada ni servicios de pago.
