# 1
# 22
# 333
# 4444
# 55555
# 666666
rows = 6
a=65
print(a)
# Outer for loop to handle number of rows
for i in range(1,rows + 1):
    # Inner for loop to handle number of columns
    # values change according to the outer loop
    for j in range(i):
        b = chr(a)
        print(b, end=" ")

        # End line after each row
    a+=1
    print()