def sort(s):
    l=[]
    for i in s:
        if i.isdigit():
            l.append(i)
    return l
s="p3thh6on is a7n oo9ps l8ang"

res=filter(lambda s:sort(s),s)
a=list(res)
print(a)