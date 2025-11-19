n=int(input("Enter How Many Tables do you want to Print:"))
if n<=0:
    print("Invalid")
else:
    for i in range(1,n+1):
        print("*"*50)
        print("Mul table for {} ".format(i))
        print("*"*50)
        for j in range(1,11):
            print("{} x {} ={}".format(i,j,i*j))
print("*"*50)