from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def ejecutar_prueba_redireccion_forzada():  # Intenta entrar al carrito sin haber iniciado sesión y comprueba que el sitio te mande al login
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    URL_PROTEGIDA = "https://mantistcy.cl/mundomichiguau/sitio/carrito.php"
    URL_LOGIN_ESPERADA = "https://mantistcy.cl/mundomichiguau/sitio/login.php"

    detalle_pasos = ""
    try:
        # Intentar acceder a una página protegida sin haber iniciado sesión
        driver.get(URL_PROTEGIDA)
        detalle_pasos += f"1. Se intentó acceder a la URL protegida: '{URL_PROTEGIDA}'.\n"

        # Esperar hasta 5 segundos a que el servidor redirija automáticamente al login
        wait.until(EC.url_to_be(URL_LOGIN_ESPERADA))

        current_url = driver.current_url
        driver.save_screenshot("Evidencia_Redirección_Forzada_a_Login.png")

        if current_url == URL_LOGIN_ESPERADA:
            mensaje = "Prueba Exitosa: El sistema redirigió correctamente al usuario no autenticado a la página de login."
            detalle_pasos += f"2. Verificación exitosa: El sistema redirigió a '{current_url}'.\n"
            return True, mensaje, detalle_pasos
        else:
            mensaje = f"Prueba Fallida: Se esperaba ser redirigido a login.php, pero la URL final fue '{current_url}'."
            detalle_pasos += "2. Verificación fallida: La URL final no es la esperada.\n"
            return False, mensaje, detalle_pasos

    except TimeoutException:
        driver.save_screenshot("Evidencia_Redirección_Forzada_a_Login.png")
        mensaje = f"Prueba Fallida: El sistema no redirigió a la página de login a tiempo. URL actual: {driver.current_url}"
        detalle_pasos += "2. Verificación fallida: No se produjo la redirección en el tiempo esperado.\n"
        return False, mensaje, detalle_pasos
    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
