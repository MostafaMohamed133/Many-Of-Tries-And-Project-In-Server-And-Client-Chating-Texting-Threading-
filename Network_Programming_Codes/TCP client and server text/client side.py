# import socket
# host="192.168.56.1"
# port=50077
# client=socket.socket()
# client.connect(host,port)
# data=input("the request from client is  :  ")
# while data!='q':
#     client.send(data.encode())
#     data2=client.recv(1024).decode()
#     print("the server response is :  " + data2)
    
# client.close()


# Tcp client text

import socket

host_ip="192.168.1.10"
host_port=3342

client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

addres=client_socket.connect((host_ip,host_port))
print("the server address is ",addres)

client_request_again=input("Do you want send a request Y/N ").upper()

while client_request_again != "N":
    
    client_request=input("the client request is  ")
    client_socket.send(client_request.encode("utf-8"))
    server_response=client_socket.recv(1024).decode("utf-8")
    if not server_response:
        break
    print("the server response is ",server_response)
    client_request_again=input("Do you want send a request Y/N ").upper()
    
     
client_socket.close()
    
    