print("Enter Values:")
d={int(val):int(val)**2 for val in input().split(",")}
print(d,type(d))
for k,v in d.items():
    print(k,"->",v)