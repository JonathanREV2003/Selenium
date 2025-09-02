from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# 1. Inicializar navegador (Chrome con Service)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# 2. Ir a Google
driver.get("https://www.google.com")

# 3. Buscar "Selenium Python"
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium Python")
search_box.send_keys(Keys.RETURN)

# 4. Esperar un poco
time.sleep(3)

# 5. Imprimir los títulos de los primeros resultados
results = driver.find_elements(By.CSS_SELECTOR, "h3")
for i, result in enumerate(results[:5]):
    print(f"{i+1}. {result.text}")

# 6. Cerrar navegador
driver.quit()
