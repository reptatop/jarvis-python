from modules.open_apps import abrir_navegador, abrir_vs_code, abrir_explorer
from modules.weather import obter_clima
from core.ai_engine import perguntar_ia
from utils.logger import salvar_log
from datetime import datetime

def executar_comando(comando):
    resposta = ""

    if "navegador" in comando:
        abrir_navegador()
        resposta = "Abrindo navegador"

    elif "visual studio" in comando:
        abrir_vs_code()
        resposta = "Abrindo VS Code"

    elif "explorer" in comando or "arquivos" in comando:
        abrir_explorer()
        resposta = "Abrindo explorador de arquivos"

    elif "clima" in comando:
        resposta = obter_clima()

    elif "hora" in comando:
        resposta = datetime.now().strftime("Agora são %H:%M")

    elif "sair" in comando:
        resposta = "Encerrando Jarvis"

    else:
        resposta = perguntar_ia(comando)

    salvar_log(comando, resposta)

    return resposta  