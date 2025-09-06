import base64
import requests


def convert_file_to_base64(url: str):
    """
    Descarga un archivo desde una URL y lo convierte a Base64.

    Args:
        url: La URL del archivo.

    Returns:
        Un diccionario con la cadena Base64 y el tipo de archivo, o un diccionario con un error.
    """
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()

        file_content = response.content

        file_base64 = base64.b64encode(file_content).decode("utf-8")
        file_type = response.headers.get("Content-Type")

        return {"file_base64": file_base64, "file_type": file_type}
    except Exception as e:
        return {"error": str(e)}
