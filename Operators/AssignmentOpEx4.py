# a=-756
# b=-545
# a=3.4
# b=5.6
# a=12.345
# b=35.45
# a=a+b
# b=a-b
# a=a-b
# print(a,b)
# only applicable for integer
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
print("*"*50)
print("Original value of a is {}".format(a))
print("Original value of b is {}".format(b))
print("*"*50)
a = a+b
b=a-b
a=a-b
print("*"*50)
print("The swapped value of a is {}".format(a))
print("The swapped value of b is {}".format(b))
print("*"*50)

