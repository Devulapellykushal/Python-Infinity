n=int(input("Enter number where to start:"))
if n<=0:
    print("Invalid number")
elif (n%2==0):
    print("The number is even")
    print("The next odd number is n-1")
    n=n-1
    while n>=1:
        print(n)
        n-=2
else:
    while n>1:
        print(n)
        n-=2
