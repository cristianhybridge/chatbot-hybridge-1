from utils import sanitizarTexto
# from utils import driver
from funciones_agentes.obtener_clima import obtener_clima
from funciones_agentes.obtener_precio_accion import obtener_precio_accion

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
options.add_argument('--disable-blink-features=AutomationControlled')


driver = webdriver.Edge(service=Service("G:/Tool Apps/Tools/edgedriver_win64/msedgedriver.exe"), options=options) # Driver de msedge

def procesar_input(inputText):
    if "accion" in inputText or "prec" in inputText:
        return obtener_precio_accion # Guarda referencia de la funcion
    if "clim" in inputText or "temperat" in inputText:
        return obtener_clima # Guarda referencia de la funcion


# ====================== Application ==============================================
print(f'>>>Hola, soy tu asistente virtual. ¿En qué puedo ayudarte hoy?'
      f'\n>>>Escribe "Clima" + "Nombre de una ciudad" para consultar la temperatura en Celsius.'
      f'\no'
      f'\n>>>Escribe "Acciones" + "Nombre de una empresa" para consultar el precio de las acciones actuales de alguna empresa.'
      f'\no'
      f'\n>>>Escribe "Salir" para cerrar. ')

while True:
    user_input = sanitizarTexto(input("---> "))

    if 'salir' in user_input:
        print("¿Te vas tan rápido?")
        print("Espero haberte ayudado, ¡llámame si necesitas algo más!")
        break

    funcion_agente = procesar_input(user_input) # Retorna la funcion que corresponda

    if funcion_agente is None:
        print ("No entendi tu solicitud. ¿Puedes volver a intentar?")
    else:
        respuesta = funcion_agente(driver, user_input)
        print(f">>>>> {respuesta}")
        print(f">>>¿Algo más?")