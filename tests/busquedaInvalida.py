from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def ejecutar_prueba_busqueda_invalida():  # Escribe un término que no existe en el buscador y comprueba que aparezca el mensaje de "no se encontraron productos"
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    detalle_pasos = ""
    try:
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/index.php")
        driver.maximize_window()
        detalle_pasos += "1. Se abrió la página de inicio (index.php).\n"

        # Ingresar un término sin sentido que no coincidirá con ningún producto del catálogo
        termino_busqueda = "qwertyuiop123"
        # El campo de búsqueda tiene name="q" en el formulario del sitio
        campo_busqueda = wait.until(EC.presence_of_element_located((By.NAME, "q")))
        campo_busqueda.send_keys(termino_busqueda)
        detalle_pasos += f"2. Se ingresó el término de búsqueda inválido: '{termino_busqueda}'.\n"

        campo_busqueda.send_keys(Keys.RETURN)
        detalle_pasos += "3. Se presionó Enter para iniciar la búsqueda.\n"

        # By.XPATH permite buscar elementos por el texto que contienen, no solo por id o clase
        mensaje_esperado = "No encontramos lo que buscas"
        elemento_mensaje = wait.until(EC.presence_of_element_located((By.XPATH, f"//p[contains(text(), '{mensaje_esperado}')]")))

        driver.save_screenshot("Evidencia_Búsqueda_con_Término_Inválido.png")
        mensaje = "Prueba Exitosa: Se mostró correctamente el mensaje de 'no hay resultados' para una búsqueda inválida."
        detalle_pasos += "4. Verificación exitosa: Se encontró el mensaje esperado en la página.\n"
        return True, mensaje, detalle_pasos

    except TimeoutException:
        driver.save_screenshot("Evidencia_Búsqueda_con_Término_Inválido.png")
        mensaje = "Prueba Fallida: No se encontró el mensaje de 'no hay resultados' tras la búsqueda."
        detalle_pasos += "4. Verificación fallida: El mensaje de 'no hay resultados' no apareció en el tiempo esperado.\n"
        return False, mensaje, detalle_pasos
    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
