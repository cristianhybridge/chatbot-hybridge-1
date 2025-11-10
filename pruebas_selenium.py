from time import sleep
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

options = Options()
driver = webdriver.Edge(service=Service("G:\Tool Apps\Tools\edgedriver_win64\msedgedriver.exe"), options=options)

driver.get("https://www.google.com")
sleep(2)
driver.get("https://hybridge.education")
sleep(2)
driver.get("https://openai.com")