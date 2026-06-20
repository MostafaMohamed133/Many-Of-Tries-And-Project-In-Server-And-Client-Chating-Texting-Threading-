import rpyc
from rpyc.utils.server import ThreadedServer

class MyService(rpyc.Service):
 
 def exposed_add_numbers(self,a,b):
     return a+b

 def exposed_sub_numbers(self,a,b):
     if (a>b):
        return a-b
     else:
       return b-a

 def exposed_multi_numbers(self,a,b):
     return a*b

 def exposed_divide_numbers(self,a,b):
     if (a>b):
         return a+b
     else:
         return b/a
    
 def exposed_great(self,user):
     return f"ba7ebak ya {user}"

if __name__=="__main__":
    print("starting the RPC server on port 18812")
    server=ThreadedServer(MyService,port=18812)
    server.start()

