import tkinter as tk
from tkinter import scrolledtext
import threading

from core.assistant import executar_comando
from core.text_to_speech import falar
from core.speech_to_text import ouvir

# =========================
# FUNÇÕES
# =========================

def processar_comando_voz():
    comando = ouvir()

    if comando:
        chat_log.insert(tk.END, f"Você: {comando}\n")

        resposta = executar_comando(comando)

        chat_log.insert(tk.END, f"Jarvis: {resposta}\n")
        chat_log.see(tk.END)

        falar(resposta)

        if "encerrando" in resposta.lower():
            root.quit()


def enviar_texto():
    comando = entrada.get()
    entrada.delete(0, tk.END)

    if comando:
        chat_log.insert(tk.END, f"Você: {comando}\n")

        resposta = executar_comando(comando)

        chat_log.insert(tk.END, f"Jarvis: {resposta}\n")
        chat_log.see(tk.END)

        falar(resposta)

        if "encerrando" in resposta.lower():
            root.quit()


def iniciar_thread_voz():
    threading.Thread(target=processar_comando_voz).start()


# =========================
# INTERFACE
# =========================

root = tk.Tk()
root.title("Jarvis AI")
root.geometry("700x550")
root.configure(bg="#0f172a")

# STATUS
status_label = tk.Label(
    root,
    text="Jarvis pronto",
    fg="#38bdf8",
    bg="#0f172a",
    font=("Arial", 12)
)
status_label.pack(pady=5)

# CHAT
chat_log = scrolledtext.ScrolledText(
    root,
    bg="#020617",
    fg="#38bdf8",
    font=("Consolas", 11)
)
chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# INPUT TEXTO
entrada = tk.Entry(root, font=("Arial", 12))
entrada.pack(fill="x", padx=10, pady=5)

# BOTÕES
frame = tk.Frame(root, bg="#0f172a")
frame.pack(pady=10)

btn_ouvir = tk.Button(
    frame,
    text="🎤 Falar",
    command=iniciar_thread_voz,
    bg="#38bdf8",
    fg="black",
    width=15
)
btn_ouvir.grid(row=0, column=0, padx=5)

btn_enviar = tk.Button(
    frame,
    text="Enviar",
    command=enviar_texto,
    bg="#22c55e",
    fg="black",
    width=15
)
btn_enviar.grid(row=0, column=1, padx=5)

btn_sair = tk.Button(
    frame,
    text="❌ Sair",
    command=root.quit,
    bg="#ef4444",
    fg="white",
    width=15
)
btn_sair.grid(row=0, column=2, padx=5)

# INICIALIZAÇÃO
falar("Jarvis com interface iniciado")

root.mainloop()