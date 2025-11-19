s= "1s3 PSt"
l= ["step","steps","stripe","stepple"]
res=[]
d={}
count=0
for i in s.lower():
    if i.isalpha():
        d[i]=count
    count+=1


