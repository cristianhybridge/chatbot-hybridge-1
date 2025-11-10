from time import sleep
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

# Configuración de Selenium
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
options.add_argument('--disable-blink-features=AutomationControlled')

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options) // driver de Chrome

driver = webdriver.Edge(service=Service("G:/Tool Apps/Tools/edgedriver_win64/msedgedriver.exe"), options=options) # Driver de msedge

empresa = "microsoft"
driver.get(f"https://www.google.com/search?q=precio+acción+{empresa}")
try:
    empresa = driver.find_element(By.CSS_SELECTOR, "div[class='PZPZlf ssJ7i B5dxMb']").text
    precio = driver.find_element(By.CSS_SELECTOR, "span[jsname='L3mUVe']").text
    print(f"{empresa}: ${precio}")
except Exception as e:
    print("No se pudo obtener el precio de la acción en este momento.")