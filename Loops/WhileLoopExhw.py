# program to print even numbers
n=int(input("Enter till where even numbers do you want:"))
if(n<=0):
    print("{} is invalid input".format(n))
else:
    if n%2==0:
        while(n>1):
            print(n)
            n=n-2
    else:
        n = n - 1
        while(n>1):

            print(n)
            n=n-2


