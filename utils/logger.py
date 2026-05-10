from datetime import datetime

def salvar_log(comando, resposta):
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | CMD: {comando} | RESP: {resposta}\n")