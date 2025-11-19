# read values and give output if its even
l=[]
while('True'):
    val=input("Enter value(Press @ to Stop):")
    if val=='@':
        break
    else:
        l.append(float(val))
print("-"*50)
for i in l:
    if i%2==0:
        print("The Even Values are:{}".format(i))
