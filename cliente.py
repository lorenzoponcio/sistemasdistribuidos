import socket
import tkinter as tk
from tkinter import messagebox

HOST = "127.0.0.1"
PORT = 5000


def calcular_area():
    base = entry_base.get().strip()
    altura = entry_altura.get().strip()

    if not base or not altura:
        messagebox.showwarning("Aviso", "Preencha base e altura.")
        return

    try:
        float(base)
        float(altura)
    except:
        messagebox.showerror("Erro", "Digite apenas números válidos.")
        return

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))

        mensagem = f"{base},{altura}"
        client.send(mensagem.encode())

        resposta = client.recv(1024).decode()
        client.close()

        label_resultado.config(text=f"Resposta do servidor: {resposta}")

    except ConnectionRefusedError:
        messagebox.showerror("Erro", "Não foi possível conectar ao servidor.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um problema: {e}")


# janela principal
janela = tk.Tk()
janela.title("Cálculo da Área do Triângulo")
janela.geometry("400x250")
janela.resizable(False, False)

# título
label_titulo = tk.Label(
    janela,
    text="Área do Triângulo",
    font=("Arial", 16, "bold")
)
label_titulo.pack(pady=10)

# base
label_base = tk.Label(janela, text="Base:")
label_base.pack()
entry_base = tk.Entry(janela, width=30)
entry_base.pack(pady=5)

# altura
label_altura = tk.Label(janela, text="Altura:")
label_altura.pack()
entry_altura = tk.Entry(janela, width=30)
entry_altura.pack(pady=5)

# botão
btn_calcular = tk.Button(
    janela,
    text="Enviar para o servidor",
    command=calcular_area
)
btn_calcular.pack(pady=15)

# resultado
label_resultado = tk.Label(
    janela,
    text="Resposta do servidor: ",
    wraplength=350,
    justify="center"
)
label_resultado.pack(pady=10)

janela.mainloop()