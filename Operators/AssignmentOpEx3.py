# # only for integer
# a=4
# b=3
# a=a*b
# b=a//b
# a=a//b
# print(a)
# print(b)
a=int(input("Enter Value of a:"))
b=int(input("Enter Value of b:"))
print("*"*50)
print("Original value of a is {}".format(a))
print("Original value of b is {}".format(b))
print("*"*50)
a=a*b
b=a//b
a=a//b
print("Swapped value of a is {}".format(a))
print("Swapped value of b is {}".format(b))