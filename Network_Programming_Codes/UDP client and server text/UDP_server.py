# UDP server text

import socket

host_IP='0.0.0.0'
host_port=5454

server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

server_socket.bind((host_IP,host_port))

while True:
    
    data,address=server_socket.recvfrom(1024)
    print("the ckient address is " ,address)
    text=data.decode("utf-8")
    print("the client request is ",text)
    server_response=input("the server response is ")
    server_socket.sendto(server_response.encode("utf-8"),(address))


# import socket

# host_IP='192.168.0.1'
# host_port=50003

# socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

# socket.bind(host_IP,host_port)

# print("the connection is successfull")

# while True:
#    address,date=socket.recvfrom(1024)
#    print("the address of client is  "+address)
#    text=date.decode("utf-8")
#    print("the request is  " + text)
#    response=input("the server response is  ")
#    socket.sendto(response.encode(),address)
 
