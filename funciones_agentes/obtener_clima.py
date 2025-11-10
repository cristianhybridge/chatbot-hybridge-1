from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
options.add_argument('--disable-blink-features=AutomationControlled')

driver = webdriver.Edge(service=Service("G:/Tool Apps/Tools/edgedriver_win64/msedgedriver.exe"),
                        options=options)  # Driver de msedge

def obtener_clima(driver, consulta):
    driver.get(f"https://www.google.com/search?q=clima+{consulta}")
    # driver.get(f"https://www.google.com/search?q=clima+tijuana")

    try:
        clima = driver.find_element(By.CSS_SELECTOR, "span[class='wob_t q8U8x']").text + "°C"
        return clima

    except Exception as e:
        return "No se pudo obtener el clima en este momento."

# print (obtener_clima(driver, ""))