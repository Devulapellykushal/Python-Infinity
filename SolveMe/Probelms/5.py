# 5. Write a Python program to count the number of strings where the string length is 2 or more
# and the first and last character are same from a given list of strings.
# 		Sample List : ['abc', 'xyz', 'aba', '1221']
# 		Expected Result : 2
l=['abc', 'xyz', 'aba', '1221','racecar','dfg']
c=0
for v in l:
    if v==v[::-1]:
        c=c+1
    else:
        continue
print(c)