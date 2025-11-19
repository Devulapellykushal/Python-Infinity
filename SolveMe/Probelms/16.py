# 16. Write a Python program to generate and print a list of first and last 5 elements where the values are
# square of numbers between 1 and 30 (both included).
l=[]
i=1
while i<=5 :
    l.append(i*i)
    i=i+1
j=26
while j<=30:
    l.append(j*j)
    j=j+1
print(l)









