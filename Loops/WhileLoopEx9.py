# factorial
n=int(input("Enter the value for whic you want factorial:"))
if n<=0:
    print("{} is Invalid Input".format(n))
else:
    f=1
    i=n
    while(n>=1):
        f=f*i
        i=i-1
