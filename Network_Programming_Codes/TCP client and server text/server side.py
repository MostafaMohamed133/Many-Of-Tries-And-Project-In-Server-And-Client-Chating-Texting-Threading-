import socket
host='26.220.46.47'
port=5555
server=socket.socket()
server.bind((host,port))
server.listen()
conn,addres=server.accept()
print("the address of client is :",addres)
while True:
    data=conn.recv(1024).decode()
    if not data:
        break
    print("the message from client :  " + data)
    data2=input("the server massege is :  ")
    conn.send(data2.encode())
conn.close()

# import socket

# host_IP='26.220.46.47'
# host_port=5555

# server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# server_socket.bind((host_IP,host_port))
# server_socket.listen()
# conn,address=server_socket.accept()
# print("the client address is ",address)

# while True:
#     client_request=conn.recv(1024).decode("utf-8")
#     if not client_request:
#         break
#     print("the client request is ",client_request)
#     server_response=input("the server response is   ")
#     conn.send(server_response.encode("utf-8"))
    
# conn.close()
# server_socket.close()

