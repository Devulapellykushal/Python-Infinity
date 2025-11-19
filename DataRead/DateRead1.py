# using input() and print()
# a=input()
# print(a,type(a))


l=[45,3,1,1,36,2,4,4,5,5,5]
# [5,4,1,45,36,3,2]
for i,v in enumerate(l):
    print(i,"----->",v,"====>",(b.append(l.count(v))))
maxc = max(b)

for i in l:
    while l.count(i)==maxc:
        res.append(l[i])
    maxc = maxc-1
print(res)
ans=res[::-1]
print(ans)



