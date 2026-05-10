from core.speech_to_text import ouvir
from core.assistant import executar_comando
from core.text_to_speech import falar
from config.settings import ASSISTANT_NAME

def iniciar():
    falar(f"{ASSISTANT_NAME} iniciado. Como posso ajudar?")

    while True:
        comando = ouvir()

        if comando:
            executar_comando(comando)

if __name__ == "__main__":
    iniciar()