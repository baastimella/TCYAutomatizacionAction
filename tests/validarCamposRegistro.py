from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def ejecutar_prueba_campos_registro_vacios():  # Intenta registrarse sin llenar nada y comprueba que el formulario muestre advertencias en los campos obligatorios
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/registro.php")
        driver.maximize_window()
        time.sleep(2)

        # translate() hace que el XPath sea insensible a mayúsculas/minúsculas
        boton_registrar = driver.find_element(By.XPATH, "//button[contains(translate(text(), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REGISTRAR')]")
        # JS click para evitar que el navbar sticky intercepte el clic
        driver.execute_script("arguments[0].click();", boton_registrar)
        time.sleep(1)

        # CSS selector [required] obtiene solo los campos que el HTML marca como obligatorios
        inputs_requeridos = driver.find_elements(By.CSS_SELECTOR, "input[required]")

        campos_invalidos = 0
        detalle_pasos = f"""
                Paso a paso ejecutado:
                1. Se abrió la URL '.../registro.php'.
                2. Se hizo clic en el botón 'Registrar' con los campos vacíos.
                3. Se verificaron las validaciones de los campos obligatorios:
        """

        # validationMessage es la alerta nativa del navegador para campos requeridos vacíos
        for input_elem in inputs_requeridos:
            nombre_campo = input_elem.get_attribute("name")
            mensaje_validacion = input_elem.get_attribute("validationMessage")
            if mensaje_validacion:
                campos_invalidos += 1
                detalle_pasos += f"   - Campo '{nombre_campo}': OK, se mostró alerta de campo obligatorio.\n"
            else:
                detalle_pasos += f"   - Campo '{nombre_campo}': FALLÓ, no se mostró alerta.\n"

        driver.save_screenshot("Evidencia_Registro_con_Campos_Vacíos.png")

        if campos_invalidos == len(inputs_requeridos) and len(inputs_requeridos) > 0:
            mensaje = "Prueba Exitosa: Se mostraron correctamente las alertas de campos obligatorios."
            return True, mensaje, detalle_pasos
        else:
            mensaje = "Prueba Fallida: No se mostraron las alertas en todos los campos obligatorios."
            return False, mensaje, detalle_pasos

    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
