
import sys
def multable():
    a = int(input("Enter the number which table do you want:"))
    if a<=0:
        print("{} is Invalid Input".format(a))
    else:
        for i in range(1,11):
            print("{} x {} = {}".format(a,i,a*i))
        sys.exit()
while True:
    multable()