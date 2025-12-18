import requests
from bs4 import BeautifulSoup
import csv
import os

url = "http://books.toscrape.com/"
response = requests.get(url)
print(response)
print(response.text)

if response.status_code == 200:
    print("fue exitosa la consulta 200")
    print(response.text[0:15])
else:
    print("Status code", response.status_code)
    
print("deca asi abajo comienza a trabajar con BeautifulSoup")

soup = BeautifulSoup(response.text, "html.parser")
print(soup)

head = soup.find("title")
print(head.get_text(strip=True))

titulo = soup.find("div", class_="col-sm-8 h1")
print(titulo.get_text(strip=True))

productos = soup.select("article.product_pod")
print(productos)

listado_producto = []
for producto in productos:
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


os.makedirs("resultados", exist_ok=True)

path_csv = "resultados/productos.csv"
with open(path_csv, "w", newline="", encoding="utf-8") as f:
    write = csv.DictWriter(f, fieldnames=["nombre", "precio", "Img_url", "estrella", "cantidad"])
    write.writeheader()
    write.writerows(listado_producto)  
print(f"extraccion completa: {len(listado_producto)} productos guardados exitosamente")
