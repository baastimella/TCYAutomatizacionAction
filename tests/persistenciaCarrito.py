from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def ejecutar_prueba_persistencia_carrito():  # Agrega un producto al carrito, navega a otra página y comprueba que el producto no se haya borrado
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

        # Los botones de agregar al carrito tienen href con la forma: ?add=ID&q=&cat=&p=1
        primer_producto_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "(//a[contains(@href, '?add=')])[1]")))
        primer_producto_btn.click()
        detalle_pasos += "2. Se agregó un producto al carrito desde la página de inicio.\n"
        time.sleep(1)

        # Verificar que el producto efectivamente quedó en el carrito antes de navegar
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/carrito.php")
        items_en_carrito_antes = driver.find_elements(By.XPATH, "//table/tbody/tr")
        if len(items_en_carrito_antes) == 0:
            raise Exception("Fallo al agregar el producto al carrito inicialmente.")
        detalle_pasos += f"3. Se verificó el carrito: {len(items_en_carrito_antes)} item(s) encontrado(s).\n"

        # Navegar a otra página para simular que el usuario cambia de sección
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/login.php")
        detalle_pasos += "4. Se navegó a la página de login para simular cambio de página.\n"
        wait.until(EC.presence_of_element_located((By.NAME, "email")))

        # Volver al carrito y comprobar que los items siguen presentes (sesión persistente)
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/carrito.php")
        detalle_pasos += "5. Se regresó a la página del carrito.\n"

        items_en_carrito_despues = driver.find_elements(By.XPATH, "//table/tbody/tr")
        driver.save_screenshot("Evidencia_Persistencia_del_Carrito.png")

        if len(items_en_carrito_despues) == len(items_en_carrito_antes) and len(items_en_carrito_despues) > 0:
            mensaje = "Prueba Exitosa: El producto permaneció en el carrito después de navegar a otra página."
            detalle_pasos += f"6. Verificación exitosa: El carrito aún contiene {len(items_en_carrito_despues)} item(s).\n"
            return True, mensaje, detalle_pasos
        else:
            mensaje = "Prueba Fallida: El producto desapareció del carrito después de navegar."
            detalle_pasos += f"6. Verificación fallida: Se esperaban {len(items_en_carrito_antes)} items pero se encontraron {len(items_en_carrito_despues)}.\n"
            return False, mensaje, detalle_pasos

    except Exception as e:
        return False, f"Prueba Fallida: Ocurrió un error inesperado - {e}", str(e)
    finally:
        driver.quit()
