# program to find the sum of n natural numbers,squares,cubes
n=int(input("Enter How Many natural nums u want:"))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    s=0
    ss=0
    cc=0
    i=1
    while(i<=n):
        print(i,i**2,i**3)
        s=s+i
        ss=ss+i**2
        cc=cc+i**3
        i=i+1
    else:
        print("Sum of {} numbers is {}".format(n,s))
        print("Sum of squares of {} numbers is {}".format(n,ss))
        print("Sum of cubes of {} numbers is {}".format(n,cc))


