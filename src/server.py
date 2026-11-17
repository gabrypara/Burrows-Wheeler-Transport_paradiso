import socket
from main import bwt_transform

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

    server.bind(("127.0.0.1", 5000))

    server.listen()

    print("Server listening...")

    conn, addr = server.accept()

    with conn:
        print("Connected client:", addr)

        message = conn.recv(1024).decode()

        print("Received message:", message)

        transformed_message = bwt_transform(message)

        conn.sendall(transformed_message.encode())