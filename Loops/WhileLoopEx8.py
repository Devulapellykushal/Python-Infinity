# program to obtain factorial of a given number
n=int(input("Enter the Number to find Factorial:"))
if n<=0:
    print("{} is Invalid input".format(n))
else:
    f=1
    i=1
    while(i<=n):
        f=f*i
        i=i+1
    else:
        print("The Factorial of {} is {}".format(n,f))
