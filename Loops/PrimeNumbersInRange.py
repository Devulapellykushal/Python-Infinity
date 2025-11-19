n=int(input("Enter The Range of Values :"))
if n<=0:
    print("{} is an Invalid Input".format(n))
else:
    print("--------------------------------")
    print("List of Prime Numbers:")
    print("--------------------------------")
    nop=0
    nopsum=0
    for i in range(2,n+1):
        res=True
        for j in range(2,i):
            if i%j==0:
                res=False
                break
        if res:
            print(i)
            nop+=1
            nopsum+=i
    else:
        print("Number of Primes within {} Range={}".format(n, nop))
        print("Sum of all Primes={}".format(nopsum))