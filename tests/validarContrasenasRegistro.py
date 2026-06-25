from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

def ejecutar_prueba_contrasenas_no_coinciden():  # Llena el registro con contraseñas distintas y comprueba que el sistema muestre un aviso de error
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    detalle_pasos = ""
    try:
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/registro.php")
        driver.maximize_window()
        detalle_pasos += "1. Se abrió la URL '.../registro.php'.\n"

        # Rellenar solo los campos que existen en el formulario: nombre, email, password, password_confirm
        driver.find_element(By.NAME, "nombre").send_keys("Usuario Prueba")
        driver.find_element(By.NAME, "email").send_keys("test@test.com")

        # Ingresar contraseñas distintas a propósito para provocar el error de validación
        driver.find_element(By.NAME, "password").send_keys("ClaveSegura123")
        driver.find_element(By.NAME, "password_confirm").send_keys("ClaveDiferente456")
        detalle_pasos += "2. Se rellenó el formulario con contraseñas que no coinciden.\n"

        # translate() permite encontrar el botón sin importar si el texto es "Registrar" o "REGISTRARME"
        boton_registrar = driver.find_element(By.XPATH, "//button[contains(translate(text(), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REGISTRAR')]")
        # JS click para evitar que el navbar sticky intercepte el clic
        driver.execute_script("arguments[0].click();", boton_registrar)
        detalle_pasos += "3. Se hizo clic en el botón 'Registrar'.\n"

        # El sitio muestra el error como un div HTML, no como una alerta JavaScript
        elemento_error = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert.alert-danger")))
        texto_error = elemento_error.text

        driver.save_screenshot("Evidencia_Registro_con_Contraseñas_No_Coincidentes.png")

        if "Las contraseñas no coinciden" in texto_error:
            mensaje = "Prueba Exitosa: Se mostró correctamente el mensaje de contraseñas no coincidentes."
            detalle_pasos += f"4. Verificación exitosa: Se encontró el mensaje de error: '{texto_error}'.\n"
            return True, mensaje, detalle_pasos
        else:
            mensaje = f"Prueba Fallida: El mensaje de error no era el esperado: '{texto_error}'."
            detalle_pasos += "4. Verificación fallida: El texto del error no era el esperado.\n"
            return False, mensaje, detalle_pasos

    except TimeoutException:
        driver.save_screenshot("Evidencia_Registro_con_Contraseñas_No_Coincidentes.png")
        mensaje = "Prueba Fallida: No apareció ningún mensaje de error tras hacer clic en registrar."
        detalle_pasos += "4. Verificación fallida: No se detectó el mensaje de error en el tiempo esperado.\n"
        return False, mensaje, detalle_pasos
    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
