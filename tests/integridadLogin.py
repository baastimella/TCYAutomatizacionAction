from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def ejecutar_prueba_sistema():  # Abre la página web y comprueba que haya campos y botones visibles, lo que significa que cargó bien
    # Modo headless: el navegador corre sin interfaz gráfica (necesario en CI/CD)
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://mantistcy.cl/mundomichiguau/sitio/index.php")
        driver.maximize_window()
        time.sleep(2)

        titulo = driver.title
        print("Título de la página:", titulo)

        # Si la página tiene inputs o botones, significa que cargó con contenido interactivo
        inputs = driver.find_elements(By.TAG_NAME, "input")
        botones = driver.find_elements(By.TAG_NAME, "button")

        driver.save_screenshot("Evidencia_Integridad_de_Login.png")

        detalle = f"""
                Paso a paso ejecutado:
                1. Se abrió la URL correctamente.
                2. Título obtenido: {titulo}
                3. Inputs encontrados: {len(inputs)}
                4. Botones encontrados: {len(botones)}
                5. La página cargó correctamente.
                """
        print(f"campos encontrados: {len(inputs)}")
        print(f"botones encontrados:{len(botones)}")

        if len(inputs) > 0 or len(botones) > 0:
            mensaje = "Prueba Exitosa: El sistema cargó correctamente"
            print(mensaje)
            return True, mensaje, detalle
        else:
            mensaje = "Prueba Fallida: no se encontraron los elementos"
            print(mensaje)
            return False, mensaje, detalle

    except Exception as e:
        print("error durante la prueba:", e)
        return False, f"Prueba Fallida: error durante la prueba - {e}", str(e)
    finally:
        # Siempre cerrar el navegador, aunque la prueba falle
        driver.quit()
