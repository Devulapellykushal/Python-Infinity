l = [1,2,3,4,5,6,7]
k = 3
# Output: [5,6,7,1,2,3,4]
i=0
j=len(l)-1
for i in range(k):
    temp=l[i]
    l[i]=l[j]
    l[j]=temp
    i+=1
    j-=1
print(l)
r=l[:3]
j=l[3:]
print(r[::-1]+j[::-1])
