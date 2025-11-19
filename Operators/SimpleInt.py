# program for cal simple int and total amount to pay
p=float(input("Enter principle Amount:"))
t=float(input("Enter Time:"))
r=float(input("Enter rate of intrest:"))
# Cal si and total
si=p*t*r/100
ta=p+si
print("*"*50)
print("\t\tResults of simple intrest")
print("*"*50)
print("\t\tSimple Intrest={}".format(si))
print("*"*50)
print("\t\tTotal Amount to pay={}".format(ta))
print("*"*50)
