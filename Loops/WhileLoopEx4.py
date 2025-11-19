# write a py program which will generate multiplication table for a given positive integer value
print("*"*50)
n=int(input("Enter the value for table output:"))
print("*"*50)
i=1
while(i<=10):
    print("{} x {} = {}".format(n,i,n*i))
    i=i+1
print("*" * 50)


