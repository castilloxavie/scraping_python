import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import random
import os
import pandas as pd

headers = {
    "user-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

base_url = "http://books.toscrape.com/catalogue/category/books_1/page-{}.html"

listado_producto = []
for page in range(1, 4):
    url = base_url.format(page)
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        productos = soup.select("article.product_pod")
    except requests.exceptions.RequestException as e:
        print(f"Error en la solicitud para la página {page}: {e}")
        continue
    
    

    for producto in productos:
        try:
            nombre = producto.find("h3").find("a")["title"]
            print(nombre)

            precio = producto.find("p", class_="price_color").get_text()
            print(precio)

            imagen = producto.find("div", class_="image_container").find("img")["src"]
            imagen_url = "http://books.toscrape.com/" + imagen
            print(imagen_url)
        
            estrellas = producto.find("p", class_="star-rating")["class"][1]
            print(estrellas)
        
            stok = producto.find("p", class_="instock availability").get_text(strip=True)
        
        
            listado_producto.append({
                "nombre": nombre,
                "precio": precio,
                "Img_url": imagen_url,
                "estrella": estrellas,
                "cantidad": stok
            })
        except Exception as ex:
            print(f"Error en el producto {nombre}: {ex}")
    sleep_time = random.uniform(1, 3)
    time.sleep(sleep_time)
    print(f"Pagina {page} procesada")


os.makedirs("resultados", exist_ok=True)

path_csv = "resultados/productos.csv"
with open(path_csv, "w", newline="", encoding="utf-8") as f:
    write = csv.DictWriter(f, fieldnames=["nombre", "precio", "Img_url", "estrella", "cantidad"])
    write.writeheader()
    write.writerows(listado_producto)  
print(f"extraccion completa: {len(listado_producto)} productos guardados exitosamente")

path_json = "resultados/productos.json"
with open(path_json, "w", encoding="utf-8") as jsonfile:
    json.dump(listado_producto, jsonfile, indent=4, ensure_ascii=False)
print(f"Datos exportados: {len(listado_producto)} productos en productos.json")


# manejdo con pandas
path_excel= "resultados/productos.xlsx"
df = pd.DataFrame(listado_producto)
df.to_excel(path_excel, index=False)
print(f"Scraping  completado {len(listado_producto)} productos guardados en productos.xlsx")

# formulario google Form

#https://docs.google.com/forms/d/e/1FAIpQLSdMexD77eis_vzTW5dz0IX-Ezg2ZAKZJgyFqxT91XW0rP85Ug/viewform?usp=pp_url&entry.2084741365=xavier&entry.1073948809=1000&entry.99541759=www.xavier.com

form_url = "https://docs.google.com/forms/d/e/1FAIpQLSdMexD77eis_vzTW5dz0IX-Ezg2ZAKZJgyFqxT91XW0rP85Ug/formResponse"
headers = {
    "user-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Referer": "https://docs.google.com/forms/d/e/1FAIpQLSdMexD77eis_vzTW5dz0IX-Ezg2ZAKZJgyFqxT91XW0rP85Ug/viewform"
}

for x, producto in enumerate(listado_producto[0:5], start=1):
    # Clean the data to match Google Forms expectations
    precio_clean = producto["precio"].replace("£", "").strip()
    # Try sending full URL for image
    img_url_clean = producto["Img_url"]

    carga = {
        "entry.2084741365": producto["nombre"],
        "entry.1073948809": precio_clean,
        "entry.99541759": img_url_clean
    }

    

    response = requests.post(form_url, data=carga, headers=headers)

    if response.status_code == 200:
        print(f"Producto {x} enviado exitosamente: {producto["nombre"]}")
    else:
        print(f"Error al enviar el producto {x}: {response.status_code}")
    time.sleep(1)
