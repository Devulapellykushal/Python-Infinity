a=[1,2,3,4,5,6]
i=a[2]
j=a[4]
s=0
for _ in range(i,j+1):
    s+=a[i]
print(s)