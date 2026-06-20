import socket
import os

host_ip=''
host_port=545
Buffer_size=500

socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

socket.bind(host_ip,host_port)
socket.listen(1)

conn,address=socket.accept()
print(address)


filename_byte=conn.recv(100)
filename=filename_byte.decode().strip()
print(filename)


filesize_byte=conn.recv(20)
filesize_str=filesize_byte.decode().strip()
filesize_int=int(filesize_str)
print(filesize_int)

recievesd=0

with open(filename)as f:
    while recievesd<filesize_int:
        data=conn.recv(Buffer_size)
        f.write(data)
        recievesd+=len(data)
        print(recievesd.filesize_int)
print(filename)


conn.close()
socket.close()