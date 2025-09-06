# BASE64-CONVERTER-API

Una API simple y eficiente para convertir archivos a formato Base64. Esta aplicación permite cargar archivos a través de endpoints RESTful y obtener su representación en Base64.

## Características:

- Conversión de archivos a Base64

- API RESTful con endpoints bien definidos

- Estructura de proyecto modular y escalable

- Configuración mediante variables de entorno

- Fácil despliegue con Docker

## Estructura del Proyecto

```
base64-converter-api/
├── .venv/                       # Entorno virtual
├── src/
│   ├── models/                  # Modelos de datos
│   ├── routes/                  # Definición de endpoints API
│   │   └── file_route.py
│   ├── services/                # Lógica de negocio
│   │   └── file_service.py
│   ├── utils/                   # Utilidades (autenticación, helpers)
│   │   └── auth.py
│   ├── __init__.py
│   └── extensions.py            # Extensiones de Flask
├── .env                         # Variables de entorno
├── .gitignore                   # Archivos que Git no realizará seguimiento
├── config.py                    # Configuración de la aplicación
├── dockerfile                   # Configuración de Docker
├── LICENSE                      # Licencia MIT
├── README.md                    # Información acerca del repositorio
├── requirements.txt             # Dependencias del proyecto
└── run.py                       # Información acerca del repositorio

```

## Instalación y Configuración

### Prerequisitos

- Python 3.12+
- pip (gestor de paquetes de Python)
- venv (entorno virtual)

### Variables de Entorno

| Variable     |           Descripción            | Valor por defecto |
| :---------   | :------------------------------: | ----------------: |
| FLASK_ENV    |       Entorno de ejecución       |       development |
| API_KEY      | Clave secreta para la aplicación |           API_KEY |

### Instalación Local

1. Clona el repositorio:

   ```bash
   git clone https://github.com/ROCS17/base64-converter-api.git
   cd base64-converter-api
   ```

2. Crea un entorno virtual:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Crea un entorno virtual:

   ```bash
   pip install -r requirements.txt
   ```

4. Configura las variables de entorno:
   Copia el archivo .env y ajusta los valores según necesites.

5. Ejecuta la aplicación:
   ```bash
   python run.py
   ```

### Usando Docker

1. Construye la imagen:
   ```bash
   docker build -t base64-converter-api .
   ```
2. Ejecuta el contenedor:
   ```bash
   docker run -p 5000:5000 base64-converter-api
   ```

## Uso de la API

### Convertir archivo a Base64

**Endpoint:** `POST /api/file/convert-to-base64`

**Descripción:** Convierte un archivo subido a su representación en Base64.

**Headers:**

`API-KEY: <API_KEY>`

**Body:**

```json
{
    "url_file": "<url_file>"
}
```

**Respuesta exitosa:**

```json
{
    "file_base64": "<file_base64>",
    "file_type": "<file_type>"
}
```

**Respuesta de error:**

```json
{
    "error": "<error>"
}
```

**Ejemplo con cURL:**

```bash
curl --request POST \
  --url http://localhost:5000/api/file/convert-to-base64 \
  --header 'API-KEY: <API_KEY>' \
  --header 'Content-Type: application/json' \
  --data '{
	"url_file": "<url_file>"
}'
```

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.
