# program for obtaining reverse of a given value without using extended slicing for both int and str data
val=input("Enter the Value:")
s=""
for ch in range(-1,-len(val)-1,-1):
    s=s+val[ch]
else:
    print("Given Value:",val)
    print("Reversed Value:",s)