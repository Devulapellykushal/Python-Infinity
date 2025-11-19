# Finding the percentage
# Sample Input 0
# 3
# Krishna 67 68 69
# Arjun 70 98 63
# Malika 52 56 60
# Malika
# Sample Output 0
# 56.00
n=int(input("Enter number of Records:"))
d={}  #empty dict for storing name,values
for _ in range(n):
    name,*marks=input().split()
    # scores=[float(mark) for mark in marks]
    # for val in marks:
    #     scores.append(float(val))
    scores=list(map(float,marks))
    d[name]=scores
print(d)
sname=input("Enter the student name:")
avgmarks=sum(d[sname])/len(d[sname])
print(sname,avgmarks) #or
# d.get(sname)