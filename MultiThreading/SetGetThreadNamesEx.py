import threading
def welcome():
    print(threading.current_thread().name)


t1=threading.Thread(target=welcome)
# print(t1.getName() #Deprecated
print("Original Sub Thread Name in main program----",t1.name)
# t1.setName("RS")  #Deprecated
t1.name="Kushal"
print("Changed Sub Tread Name------",t1.name)