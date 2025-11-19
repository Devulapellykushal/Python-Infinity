import time
import threading
def odd(n):
    if n<=0:
        print("Invalid Input")
    else:
        for val in range(1,n+1,2):
            print("odd no-->",val)
            time.sleep(1)
def even(n):
    if n<=0:
        print("Invalid Input")
    else:
        for val in range(2,n+1,2):
            print("Even no-->",val)
            time.sleep(1)


n=int(input("Enter val:"))
t1=threading.Thread(target=odd,args=(n,))
t2=threading.Thread(target=even,args=(n,))
t1.start()
t2.start()