n=7
a=0
for i in reversed(range(0,n+2)):
    for j in range(i):
        print(j,end="  ")
    a+=1
    print()