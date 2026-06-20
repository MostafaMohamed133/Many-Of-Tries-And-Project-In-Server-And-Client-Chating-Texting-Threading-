import socket
import threading

ip = ''
port = 88

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((ip, port))
server_socket.listen()

clients = []
nicknames = []

def broadcast(message):
    for client in clients:
        client.send(message)


def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            client.close()
            clients.remove(client)

            nickname = nicknames[index]
            nicknames.remove(nickname)

            broadcast(f"{nickname} has left the group".encode('utf-8'))
            break


def receive():
    while True:
        client, add = server_socket.accept()
        print("New connection from:", add)

        client.send("name".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')

        nicknames.append(nickname)
        clients.append(client)

        print(f"User {nickname} connected!")
        broadcast(f"{nickname} joined the chat!".encode('utf-8'))

        client.send("Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()


print("Server is running...")
receive()
