numbers=[2,7,11,15]
target=9
i=0
l=[]
j=len(numbers)-1
while i<j:
    if numbers[i]+numbers[j]==target:
        l.append(i)
        l.append(j)
        print(l)
        break
    else:
        j-=1
i+=1
print(l)