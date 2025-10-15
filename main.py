from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_google_search():
    """Prueba 1: Buscar en Google"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.google.com")
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Selenium Python")
    search_box.send_keys(Keys.RETURN)
    time.sleep(3)
    results = driver.find_elements(By.CSS_SELECTOR, "h3")
    for i, result in enumerate(results[:5]):
        print(f"{i+1}. {result.text}")
    driver.quit()

def test_multiple_google_searches():
    """Prueba 2: Realizar múltiples búsquedas en Google con delay"""
    options = Options()
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--disable-blink-features=AutomationControlled')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://www.google.com")

    search_terms = ["GatitaSexi69", "Automatización con Selenium", "Tutorial Selenium WebDriver"]

    for term in search_terms:
        try:
            # Buscar el cuadro de búsqueda y realizar la búsqueda
            search_box = driver.find_element(By.NAME, "q")
            search_box.clear()
            search_box.send_keys(term)
            search_box.send_keys(Keys.RETURN)

            # Esperar un momento para cargar los resultados
            time.sleep(3)

            # Imprimir los títulos de los primeros resultados
            results = driver.find_elements(By.CSS_SELECTOR, "h3")
            print(f"\nResultados para '{term}':")
            for i, result in enumerate(results[:5]):
                print(f"{i+1}. {result.text}")

            # Volver a la página principal de Google
            driver.get("https://www.google.com")

            # Delay entre búsquedas
            time.sleep(3)
        except Exception as e:
            print(f"Error durante la búsqueda de '{term}':", e)

    driver.quit()

def test_navigate_pages():
    """Prueba 3: Navegar entre páginas"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.selenium.dev/")
    print("Título de la página inicial:", driver.title)
    try:
        # Esperar a que el enlace de documentación esté presente
        documentation_link = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a[href='/documentation/webdriver/']"))
        )
        documentation_link.click()
        time.sleep(3)
        print("Título después de navegar:", driver.title)
    except Exception as e:
        print("Error al navegar a la página de documentación:", e)
    finally:
        driver.quit()

def test_handle_alert():
    """Prueba 3: Manejar alertas en una página alternativa"""
    options = Options()
    options.add_argument('--ignore-certificate-errors')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://testpages.herokuapp.com/styled/alerts/alert-test.html")
    try:
        time.sleep(3)
        # Hacer clic en el botón para mostrar la alerta
        driver.find_element(By.ID, "alertexamples").click()
        alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
        print("Texto de la alerta:", alert.text)
        alert.accept()
    except Exception as e:
        print("Error al manejar la alerta:", e)
    finally:
        driver.quit()

def test_fill_form():
    """Prueba 4: Llenar un formulario en una página alternativa"""
    options = Options()
    options.add_argument('--ignore-certificate-errors')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://testpages.herokuapp.com/styled/basic-html-form-test.html")
    try:
        # Llenar los campos del formulario
        driver.find_element(By.NAME, "username").send_keys("JohnDoe")
        driver.find_element(By.NAME, "password").send_keys("12345")
        driver.find_element(By.NAME, "comments").send_keys("Este es un comentario de prueba.")

        # Seleccionar opciones
        driver.find_element(By.CSS_SELECTOR, "input[value='cb1']").click()
        driver.find_element(By.CSS_SELECTOR, "input[value='rd1']").click()

        # Esperar para apreciar el formulario lleno
        time.sleep(5)

        # Enviar el formulario
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='submit']"))
        )
        submit_button.click()

        # Esperar un momento para ver el resultado
        time.sleep(5)
    except Exception as e:
        print("Error al llenar el formulario:", e)
    finally:
        driver.quit()

def test_take_screenshot():
    """Prueba 5: Tomar una captura de pantalla de una página confiable"""
    options = Options()
    options.add_argument('--ignore-certificate-errors')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://picsum.photos/")
    try:
        # Esperar para apreciar la página antes de tomar la captura
        time.sleep(5)
        driver.save_screenshot("screenshot.png")
        print("Captura de pantalla guardada como 'screenshot.png'")
        # Esperar para apreciar el resultado después de la captura
        time.sleep(2)
    except Exception as e:
        print("Error al tomar la captura de pantalla:", e)
    finally:
        driver.quit()

def menu():
    """Menú para ejecutar pruebas"""
    while True:
        print("\nMenú de pruebas Selenium:")
        print("1. Buscar en Google")
        print("2. Multiples búsquedas entre páginas")
        print("3. Navegar entre páginas")
        print("4. Manejar alertas")
        print("5. Llenar un formulario")
        print("6. Tomar una captura de pantalla")
        print("7. Salir")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            test_google_search()
        elif opcion == "2":
            test_multiple_google_searches()
        elif opcion == "3":
            test_navigate_pages()
        elif opcion == "4":
            test_handle_alert()
        elif opcion == "5":
            test_fill_form()
        elif opcion == "6":
            test_take_screenshot()
        elif opcion == "7":
            print("Saliendo del menú.")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()
