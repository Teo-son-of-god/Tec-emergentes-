import requests # Importa requests para hacer peticiones HTTP

def traductor(txt,lan,entrada=1):
    """
    Traduce un texto de español a otras lenguas y veceversa usando la API gratuita de MyMemory
    Parametros:
        txt (str): Mensaje para solicitar al usuario el teexto a traducir
        lan (str): Solicita el lenguaje es|en en|es es|fr fr|es es|it it|es es|pt pt|es
        enrtada: 1 -> Si requiere entrada desde teclado 0 -> Si no se requiere
    Retorna:
        str: Texto traducido al ingles
    """
    
    try:
        # Solicita al usuario que ingrese un text en español
        if entrada == 1:
            entrada = input(f"{txt}")
        else:
            entrada = txt # Toma el texto que se envia desde txt para traducirlo
            
            # Define la url de la API de traduccion
            
            url = "https://api.mymemory.translated.net/get"
            
            # Especifica los parametros para la traduccion de espalol a ingles
            
            params= {"q": entrada, "langpair": f"{lan}"}
            
            # Realiza la solicirud a la API
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            #Extrae el texto traducido del JSON de respuesta
            texto_traducido = response.json()["responseData"]["translatedText"]
            
            # Retorna el texto traducido
            return texto_traducido
    except requests.exceptions.RequestException as e:
        print(f"Error en la traduccion: {e}")
        return entrada