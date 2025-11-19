# program for deciding whether the given number is perfect or not
val=int(input("Enter the number:"))
if val<=0:
    print("{} is Invalid Input".format(val))
else:
    s=0
    for i in range(1,val//2+1):
            s=s+i
    else:
        if s==val:
            print("{} is a perfect Number".format(val))
        else:
            print("{} is not perfect number".format(val))