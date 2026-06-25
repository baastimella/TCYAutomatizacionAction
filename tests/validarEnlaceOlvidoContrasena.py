from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def ejecutar_prueba_enlace_olvido_contrasena():  # Hace clic en "¿Olvidaste tu contraseña?" y comprueba que lleve a la página correcta
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    URL_LOGIN = "https://mantistcy.cl/mundomichiguau/sitio/login.php"
    URL_RECUPERACION_ESPERADA = "https://mantistcy.cl/mundomichiguau/sitio/recuperar_contrasena.php"

    detalle_pasos = ""
    try:
        driver.get(URL_LOGIN)
        driver.maximize_window()
        detalle_pasos += f"1. Se abrió la página de login: '{URL_LOGIN}'.\n"

        # Buscar el enlace por su texto visible exacto y hacer clic en él
        enlace = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "¿Olvidaste tu contraseña?")))
        enlace.click()
        detalle_pasos += "2. Se hizo clic en el enlace '¿Olvidaste tu contraseña?'.\n"

        # Confirmar que la URL cambió a la página de recuperación de contraseña
        wait.until(EC.url_to_be(URL_RECUPERACION_ESPERADA))
        current_url = driver.current_url
        driver.save_screenshot("Evidencia_Enlace_de_Olvido_de_Contraseña.png")

        mensaje = "Prueba Exitosa: El enlace de olvido de contraseña redirigió correctamente."
        detalle_pasos += f"3. Verificación exitosa: La URL actual es '{current_url}'.\n"
        return True, mensaje, detalle_pasos

    except TimeoutException:
        driver.save_screenshot("Evidencia_Enlace_de_Olvido_de_Contraseña.png")
        mensaje = f"Prueba Fallida: No se pudo verificar la redirección a la página de recuperación. URL actual: {driver.current_url}"
        detalle_pasos += "3. Verificación fallida: La redirección no ocurrió o la URL no es la esperada.\n"
        return False, mensaje, detalle_pasos
    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
