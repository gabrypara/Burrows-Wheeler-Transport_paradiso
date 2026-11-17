import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:

    client.connect(("127.0.0.1", 5000))

    message = input("Insert a word: ")

    client.sendall(message.encode())

    risposta = client.recv(1024)

    print("BWT result:", risposta.decode())