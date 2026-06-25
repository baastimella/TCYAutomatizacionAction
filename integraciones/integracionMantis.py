
import requests
import os

TOKEN = "bK7PfZ7jZEPwOEN1EF2Q24XlNjerX9R0"
BASE_URL = "https://mantistcy.cl/mantis/api/rest/issues"

def obtener_proyectos_mantis():
    # Consulta la API para listar los issues actuales y verificar conectividad
    headers = {"Authorization": TOKEN}
    response = requests.get(BASE_URL, headers=headers)
    print(response.status_code)
    print(response.text)

def enviar_resultado_mantis(resumen, descripcion, detalle, screenshots=None):
    headers = {
        "Authorization": TOKEN,
        "Content-Type": "application/json"
    }

    # Construir el cuerpo del issue con los campos personalizados del proyecto
    payload = {
        "summary": resumen,
        "description": descripcion,
        "project": {
            "name": "grupo1 - Reyes - Toledo - Zuñiga - Mella - Rodriguez - Contreras"
        },
        "category": {
            "name": "Caja Negra"
        },
        "custom_fields": [
            {
                "field": {"name": "Resultado Esperado"},
                "value": "La página principal debe cargar correctamente"
            },
            {
                "field": {"name": "Tipo Prueba"},
                "value": "Funcional "
            },
            {
                "field": {"name": "Resultado Obtenido"},
                "value": detalle
            }
        ]
    }

    # Crear el issue en Mantis
    response_issue = requests.post(BASE_URL, json=payload, headers=headers)

    if response_issue.status_code != 201:
        return response_issue.status_code, f"Error al crear la incidencia: {response_issue.text}"

    # Si el issue se creó, adjuntar las capturas de pantalla como archivos
    if screenshots:
        issue_id = response_issue.json().get("issue", {}).get("id")
        if issue_id:
            upload_url = f"{BASE_URL}/{issue_id}/files"
            for screenshot_path in screenshots:
                if os.path.exists(screenshot_path):
                    with open(screenshot_path, 'rb') as f:
                        file_data = {
                            'name': os.path.basename(screenshot_path),
                            'content': f.read()
                        }
                        file_headers = {"Authorization": TOKEN}
                        requests.post(upload_url, headers=file_headers, files={'file': (file_data['name'], file_data['content'])})

    return response_issue.status_code, response_issue.text
