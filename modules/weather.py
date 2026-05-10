import requests

def obter_clima(cidade="São Paulo"):
    try:
        url = f"https://wttr.in/{cidade}?format=3"
        response = requests.get(url)
        return response.text
    except:
        return "Não consegui obter o clima."