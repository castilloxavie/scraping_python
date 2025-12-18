import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

chrome_path_diver = "chromedriver.exe"

opcion = webdriver.ChromeOptions()
opcion.add_argument("--start-maximized")
opcion.add_argument("--disable-blink-features=AutomationControlled")

services = Service(executable_path=chrome_path_diver)
driver = webdriver.Chrome(service=services, options=opcion)

url = "http://quotes.toscrape.com/scroll"
driver.get(url)

SCROLL_PAUSE_TIME = 3

last_height = driver.execute_script("return document.body.scrollHeight")

for i in range(10):  # Aumenté el rango para asegurar cargar todas las citas
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(SCROLL_PAUSE_TIME)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

html = driver.page_source
driver.quit()

soup = BeautifulSoup(html, "html.parser")
quotes = soup.select("div.quote")


print("Citas encontradas", len(quotes))
for quote in quotes:
    text = quote.find("span", class_="text").get_text()
    author = quote.find("small", class_="author").get_text()
    print(f"{text} - {author}")
