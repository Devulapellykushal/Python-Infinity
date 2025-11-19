# program to obtain prime numbers in the given range
n=int(input("Enter the range:"))
if n<=0:
    print("{} is Invalid Input".format(n))
else:
    for num in range(2,n+1):
        res = "prime"
        for i in range(2, num):
            if num % i == 0:
                res = "Not prime"
                break
        if res == 'prime':
            print("{} ".format(num))
