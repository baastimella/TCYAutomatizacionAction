from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def ejecutar_prueba_menu_movil():  # Simula un celular y comprueba que aparezca el ícono de menú (☰) en vez del menú completo
    # Simular un iPhone X fijando el tamaño de ventana a 375x812 píxeles
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=375,812")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 5)

    detalle_pasos = ""
    try:
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/index.php")
        detalle_pasos += "1. Se abrió la página de inicio con una resolución de 375x812.\n"

        # En móvil, Bootstrap muestra el botón hamburguesa (navbar-toggler) en lugar del menú completo
        menu_hamburguesa_xpath = "//button[contains(@class, 'navbar-toggler')]"
        wait.until(EC.visibility_of_element_located((By.XPATH, menu_hamburguesa_xpath)))
        menu_hamburguesa_visible = True
        detalle_pasos += "2. Verificación del menú hamburguesa: Visible (OK).\n"

        # El menú de escritorio (navbarNav) debe estar colapsado (oculto) en pantallas pequeñas
        menu_escritorio_xpath = "//div[@id='navbarNav']"
        menu_escritorio_no_visible = not driver.find_element(By.XPATH, menu_escritorio_xpath).is_displayed()
        detalle_pasos += "3. Verificación del menú de escritorio: No visible (OK).\n"

        driver.save_screenshot("Evidencia_Validación_de_Menú_Móvil.png")

        if menu_hamburguesa_visible and menu_escritorio_no_visible:
            mensaje = "Prueba Exitosa: La interfaz móvil se muestra correctamente, con el menú de hamburguesa visible y el de escritorio oculto."
            detalle_pasos += "4. Resultado: La vista móvil se renderizó como se esperaba.\n"
            return True, mensaje, detalle_pasos
        else:
            mensaje = "Prueba Fallida: La interfaz móvil no se muestra correctamente."
            return False, mensaje, detalle_pasos

    except Exception as e:
        driver.save_screenshot("Evidencia_Validación_de_Menú_Móvil.png")
        mensaje = f"Prueba Fallida: Ocurrió un error al verificar la vista móvil - {e}"
        detalle_pasos += f"Error: {e}\n"
        return False, mensaje, detalle_pasos
    finally:
        driver.quit()
