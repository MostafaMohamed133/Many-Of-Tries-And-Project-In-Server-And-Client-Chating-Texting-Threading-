# UDP client text

import socket

host_IP='10.0.0.0'
host_port=5458

client_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

send_again=input("do you want send text again Y/N").upper()

while send_again=='Y' :
    
    client_request=input("the client request is ")
    client_socket.sendto(client_request.encode("utf-8"),(host_IP,host_port))
    data,server_response=client_socket.recvfrom(1024)
    print("the address of server is ",server_response)
    text=data.decode("utf-8")
    print("the server response is ",text)
    send_again=input("do you want send text again Y/N").upper()



# import socket

# host_ip='192.168.0.5'
# host_port=50003

# socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

# request=input("the request is  ")
# socket.sendto(request.encode(),(host_port,host_ip))

# data,address=socket.recvfrom(1024)
# print("addrees"+address)
# text=data.decode()
# print(data)

# while request!='q':
#     request=input("the request is  ")
#     socket.sendto(request.encode(),(host_port,host_ip))
#     data,address=socket.recvfrom(1024)
#     print("addrees"+address)
#     text=data.decode()
#     print(data)