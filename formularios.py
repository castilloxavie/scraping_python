import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

chrome_path_diver = "chromedriver.exe"

opcion = webdriver.ChromeOptions()
opcion.add_argument("--start-maximized")
opcion.add_argument("--disable-blink-features=AutomationControlled")

services = Service(executable_path=chrome_path_diver)
driver = webdriver.Chrome(service=services, options=opcion)

url = "http://quotes.toscrape.com/"
driver.get(url)
time.sleep(8)

try:
    login_link = driver.find_element(By.CSS_SELECTOR, "a[href='/login']")
    login_link.click()
    print("click en el login")
except Exception as e:
    print(f"Erro: no se encontro el enlace. detalle {e}")

driver.find_element(By.NAME, "username").send_keys("xavier-admin")
driver.find_element(By.NAME, "password").send_keys("12345")

driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
time.sleep(5)

soup = BeautifulSoup(driver.page_source, "html.parser")
tags_box = soup.find("div", class_="tags-box")
if tags_box:
    tags = [tag.get_text(strip=True) for tag in tags_box.find_all("a" , class_="tag")]
    print("top ten Tags")
    for tag in tags:
        print(f"- {tag}")
else:
    print("No se encontró la caja de tags. Verifica si el login fue exitoso o si la página cambió.")
    print("Título de la página actual:", driver.title)

driver.quit()
