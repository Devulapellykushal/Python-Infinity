# program using single assignment
a = int(input("Enter a value a:"))
b = int(input("Enter a value b:"))
print("*"*50)
print("Original Value of a is {}".format(a))
print("Original Value of b is {}".format(b))
print("*"*50)

# take a temperory var
temp = a
a = b
b = temp
print("Swapped value of a is {}".format(a))
print("Swapped value of b is {}".format(b))
print("*"*50)
