# program for deciding whether the given number is prime or not
n=int(input("ENter a number to decided prime/not:"))
if n<=1:
    print("{} is invalid input".format(n))
else:
    res="prime"
    for i in range(2,n):
        if n%i==0:
            res="Not prime"
            break
    if res=='prime':
        print("{} is a Prime number".format(n))
    else:
        print("{} is not a Prime number".format(n))