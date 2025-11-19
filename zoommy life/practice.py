# find max subarrray sum
a=[-2, 1, -3, 4, -1, 2, 1, -5, 4]
l=[]
for i in range(len(a)):
    for j in range(i,len(a)):
        l.append(sum(a[i:j+1]))
print(max(l))

