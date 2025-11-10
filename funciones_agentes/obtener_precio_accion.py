from selenium.webdriver.common.by import By

def obtener_precio_accion(driver, consulta):
    driver.get(f"https://www.google.com/search?q=precio+acción+{consulta}")
    # driver.get(f"https://www.google.com/search?q=precio+acción+microsoft")

    try:
        empresa = driver.find_element(By.CSS_SELECTOR, "div[class='PZPZlf ssJ7i B5dxMb']").text

        precio = driver.find_element(By.CSS_SELECTOR, "span[jsname='L3mUVe']").text

        divisa = driver.find_element(By.CSS_SELECTOR, "span[jsname='T3Us2d']").text

        ticker = driver.find_element(By.CSS_SELECTOR, "div[class='iAIpCb PZPZlf']").text
        
        return f"{empresa} [{ticker}]  ${precio} {divisa.upper()}."
    except Exception as e:
        return "No se pudo obtener el precio de la acción en este momento."

# print(obtener_precio_accion(driver, ""))