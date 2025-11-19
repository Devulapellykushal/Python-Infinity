s = "the sky is blue"
start=0
a=s.strip().split(" ")
end=len(a)-1
while start<=end:
    temp=a[start]
    a[start]=a[end]
    a[end]=temp
    start+=1
    end-=1
sss= ' '.join(a)
print(sss)