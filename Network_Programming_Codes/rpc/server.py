import rpyc
from rpyc.utils.server import ThreadedServer

class My_Servecie(rpyc.Service):
    def exposed_add(self,a,b):
        return a+b
    
    def exposed_sub(self,a,b):
        if(a>b):  
          return a-b
        else:
            return b-a
        
    def exposed_multi(self,a,b):
        return a*b
    
    def exposed_div(self,a,b):
        return a/b
    
    def exposed_name(self,name):
        return f"welcome yaa {name}"
    
if __name__=='__main__':
    print("running on port 18814")
    server=ThreadedServer(My_Servecie,port=18814)
    server.start()
    