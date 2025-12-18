import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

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
quotes_set = set()

for i in range(3):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(SCROLL_PAUSE_TIME)
    new_height = driver.execute_script("return document.body.scrollHeight")
    
    quotes = driver.find_elements(By.CLASS_NAME, "quote")
    for quote in quotes:
        text = quote.find_element(By.CLASS_NAME, "text").text
        quotes_set.add(text)
        
    if new_height == last_height:
        break
    last_height = new_height
driver.quit()

print(f"Total de frases: {len(quotes_set)}")
for quote in quotes_set:
    print(quote)
