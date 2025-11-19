a=[-1,0,-2,7,8]
l=[]

for i in range(0,len(a)):
    for j in range(i+1,len(a)+1):
        l.append((a[i:i+j]))
print(l)
