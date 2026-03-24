import socket

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor aguardando conexão...")

while True:
    conn, addr = server.accept()
    print(f"Conectado por {addr}")

    data = conn.recv(1024).decode()

    try:
        base, altura = map(float, data.split(','))

        if base <= 0 or altura <= 0:
            resposta = "Erro: valores devem ser maiores que zero."
        else:
            area = (base * altura) / 2
            resposta = f"Área: {area:.2f}"

    except:
        resposta = "Erro: dados inválidos."

    conn.send(resposta.encode())
    conn.close()