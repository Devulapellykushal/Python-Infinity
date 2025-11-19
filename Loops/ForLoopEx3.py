# program for Generating mul Table for a Given +ve Number
n=int(input("Enter the value of n:"))
if n<=0:
    print("{} is Invalid Input".format(n))
else:
    for i in range(1, 11):
        print("{} x {} = {}".format(n, i, n * i))
    else:
        print("-" * 50)




