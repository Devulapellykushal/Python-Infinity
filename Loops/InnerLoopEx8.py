l=list()
while(True):
    value=input("Enter values to append in list:")
    if value=='!':
        break
    else:
        l.append(int(value))
print("List of values of l:",l)
for i in l:
    if i<=0:
        print("*"*50)
        print("{} is Invalid input".format(i))
        continue
    print("*"*50)
    print("Mul table for {} ".format(i))
    print("*"*50)
    for j in range(1,11):
        print("{} x {} ={}".format(i,j,i*j))
print("*"*50)