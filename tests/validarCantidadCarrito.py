from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def ejecutar_prueba_cantidad_carrito():  # Intenta poner cantidad 0 y cantidad negativa en el carrito, y comprueba que el sistema lo corrija a 1
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    detalle_pasos = ""
    try:
        # Pre-condición: agregar un producto para que el carrito no esté vacío al llegar
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/index.php")
        driver.maximize_window()
        btn = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[contains(@href, '?add=')])[1]")))
        # JS click para evitar que el navbar sticky intercepte el clic
        driver.execute_script("arguments[0].click();", btn)
        detalle_pasos += "1. Se agregó un producto al carrito como pre-condición.\n"
        time.sleep(1)

        driver.get("https://mantistcy.cl/mundomichiguau/sitio/carrito.php")
        detalle_pasos += "2. Se navegó a la página del carrito.\n"

        cantidad_input = wait.until(EC.presence_of_element_located((By.NAME, "cantidad")))

        # Ingresar 0 y quitar el foco con un click en el body para activar la validación del campo
        cantidad_input.clear()
        cantidad_input.send_keys("0")
        driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(0.5)
        valor_despues_cero = cantidad_input.get_attribute("value")

        paso3_exitoso = valor_despues_cero == "1"
        detalle_pasos += f"3. Se intentó cambiar la cantidad a '0'. Resultado: el valor es '{valor_despues_cero}'. {'OK' if paso3_exitoso else 'FALLÓ'}\n"

        # Repetir con valor negativo para verificar que tampoco lo permite
        cantidad_input.clear()
        cantidad_input.send_keys("-2")
        driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(0.5)
        valor_despues_negativo = cantidad_input.get_attribute("value")

        paso5_exitoso = valor_despues_negativo == "1"
        detalle_pasos += f"4. Se intentó cambiar la cantidad a '-2'. Resultado: el valor es '{valor_despues_negativo}'. {'OK' if paso5_exitoso else 'FALLÓ'}\n"

        driver.save_screenshot("Evidencia_Validación_de_Cantidad_en_Carrito.png")

        if paso3_exitoso and paso5_exitoso:
            mensaje = "Prueba Exitosa: El sistema impidió correctamente el ingreso de cantidades inválidas (0 y negativas)."
            detalle_pasos += "5. Verificación exitosa: El campo de cantidad se restableció a '1' en ambos casos.\n"
            return True, mensaje, detalle_pasos
        else:
            mensaje = "Prueba Fallida: El sistema permitió el ingreso de cantidades inválidas en el carrito."
            detalle_pasos += "5. Verificación fallida: El campo de cantidad no se comportó como se esperaba.\n"
            return False, mensaje, detalle_pasos

    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
