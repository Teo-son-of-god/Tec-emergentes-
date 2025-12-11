import requests # importa requests para hacer peticiones http
from bs4 import BeautifulSoup # Permite procesar documentos HTML, XML para extraes datos

def scraping():
    """
    Realiza el parseo de los titulo de las peliculas mas taquilleras de la historia
    """
    
    # URL del sitio para scrapear
    
    url = 'https://www.sensacine.com/noticias/cine/noticia-1000013021/'
    
    response = requests.get(url)
    
    """
    response.txr: contiene el codigo html de la pagina obtenida con requests
    BeautifulSoup(response.text, 'HTML.parser'):
    Analiza el HTML y lo convierte a un objeto BeautifulSoup
    permite extraer u buscar elementos con los metodos .find(), .find_all(), select()
    soup es el objeto que contiene el html ya procesado 
    """
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Extraer la peliculas referenciadas en la pagina filtrando por la etiqueta y la clase
    
    for item in soup.find_all("h2", class_="bo-h2"):
        print(item.text)