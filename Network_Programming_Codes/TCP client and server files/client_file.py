import socket
import os

host_ip=''
host_port=97678
Buffer_size=500
filename=""

socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

if os.path.exists(filename):
    filesize=os.path.getsize(filename)
    
    socket.connect(host_ip,host_port)
    
    filename=filename.ljust(100)
    socket.send(filename.encode())
    
    
    filesize=str(filesize).ljust(20)
    socket.send(filesize.encode())
    
    with open(filename,"wn")as f:
        while True:
            read_bytes=f.read(Buffer_size)
            socket.sendall(read_bytes)
    socket.close()
    
            

