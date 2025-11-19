# program for finding product of n natural numbers
n=int(input("Enter n:"))
if n<=0:
    print("{} is an Invalid Input".format(n))
else:
    p=1
    i=1
    while(i<=n):
        p=p*i
        i=i+1
    else:
        print("The Product of {} Natural Numbers is {}".format(n,p))
