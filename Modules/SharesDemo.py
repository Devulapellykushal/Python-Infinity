# SharesDemo.py---------->Viewer
import Shares,time,importlib
def dispshares(d):
    print("-"*50)
    print("\tShareName\tShareValue")
    print("-" * 50)
    for name,value in d.items():
        print("\t{}\t\t\t{}".format(name,value))
    print("-" * 50)

#Main Program
d=Shares.sharesinfo()
dispshares(d)
print("I am going to sleep for 10 Seconds")
time.sleep(10)
print("I am coming-out-off sleep after 10 Seconds")
importlib.reload(Shares)
d=Shares.sharesinfo()
dispshares(d)
print("I am going to sleep for 10 Seconds")
time.sleep(10)
print("I am coming-out-off sleep after 20 Seconds")
importlib.reload(Shares)
d=Shares.sharesinfo()
dispshares(d)