# program for reading values from keywords and find sum and average
l=[]
while('True'):
    val=input("Enter value(Press @ to Stop):")
    if val=='@':
        break
    else:
        l.append(float(val))
print("-"*50)
print(l)
s=0
for v in l:
    s=s+v
else:
    print("sum={}".format(round(s,2)))
    print("Average={}".format(s/len(l)))

