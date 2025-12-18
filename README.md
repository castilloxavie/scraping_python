# Scraping de Libros con Python

Este proyecto es una colección de scripts en Python para realizar web scraping en el sitio [Books to Scrape](http://books.toscrape.com/). Incluye técnicas para scraping básico, paginación, contenido dinámico, formularios y scrolling, utilizando librerías como Selenium y Playwright.

## Librerías Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-FFD43B?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-45ba4b?style=for-the-badge&logo=playwright&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-000000?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)

## Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/castilloxavie/scraping_python.git
   cd scraping_python
   ```

2. Instala las dependencias:
   ```bash
   pip install requests beautifulsoup4 selenium pandas playwright
   ```

3. Para Playwright, instala los navegadores:
   ```bash
   playwright install
   ```

4. Asegúrate de tener ChromeDriver para Selenium (incluido en el proyecto como `chromedriver.exe`).

## Uso

Ejecuta los scripts según la técnica de scraping deseada:

- **Scraping básico**: `python scraping.py`
- **Paginación**: `python paginacion.py`
- **Contenido dinámico con Selenium**: `python dinamicas.py`
- **Contenido dinámico con Playwright**: `python dinamica_paywright.py`
- **Formularios con Selenium**: `python formularios.py`
- **Formularios con Playwright**: `python formularios_paywright.py`
- **Scrolling con Selenium**: `python scroll.py`
- **Scrolling con Playwright**: `python scroll_paywright.py`

## Descripción de Scripts

- `scraping.py`: Scraping básico de una página estática.
- `paginacion.py`: Scraping con paginación, exporta a CSV, JSON y Excel, y envía datos a Google Forms.
- `dinamicas.py`: Manejo de contenido dinámico usando Selenium.
- `dinamica_paywright.py`: Manejo de contenido dinámico usando Playwright.
- `formularios.py`: Interacción con formularios usando Selenium.
- `formularios_paywright.py`: Interacción con formularios usando Playwright.
- `scroll.py`: Manejo de scrolling infinito usando Selenium.
- `scroll_paywright.py`: Manejo de scrolling infinito usando Playwright.

## Salidas

Los datos extraídos se guardan en la carpeta `resultados/` en formatos:
- `productos.csv`
- `productos.json`
- `productos.xlsx`

Además, algunos scripts envían datos a un formulario de Google Forms.

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.
