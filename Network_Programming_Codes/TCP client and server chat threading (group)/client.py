import socket
import threading

host_ip=''
host_port=545

my_name=input("what is you name ")

socket=socket.socket(socket.SOCK_STREAM,socket.AF_INET)

socket.connect((host_ip,host_port))

def revieve():
    while True:
        try:
            message=socket.recv(1024).decode()
            if message=='name':
                socket.send(my_name.encode("ascii"))
            else:
                print(message)
        except:
            print("an error was happend")
            socket.close()
            break
def write():
    message=f'{my_name}:input("")'
    socket.send(message.encode('ascii'))

revieve_thread=threading.Thread(target=revieve)
revieve_thread.start()

write_thread=threading.Thread(target=write)
write_thread.start()