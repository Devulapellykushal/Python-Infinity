# write a py program which will generate n to 1 where n is a positive integer value
n=int(input("Enter Value of n:"))
if n<=0:
    print("{} is an Invalid Input".format(n))
else:
    print("*"*50)
    print("Numbers within {}:".format(n))
    i=n #initialisation
    while(i>=1):#conditional
        print(i)
        i-=1#updation
    else:
        print("-"*50)
