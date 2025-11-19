# list operations
# get the number of commands
n = int(input("Enter no. of commands you have:"))
l = []  # create an empty list for performing n commands on lst data
for _ in range(n): # for iterating n commands
    commands=input().strip().split()
    # print(commands,type(commands))
    if commands[0]=="print":
        print(l)
    elif commands[0]=="sort":
        l.sort()
    elif commands[0]=="reverse":
        l.reverse()
    elif commands[0]=="pop":
        l.pop()
    elif commands[0]=="remove":
        val=int(commands[1])
        l.remove(val)
    elif commands[0]=="reverse":
        l.reverse()
    elif commands[0]=="append":
        val=int(commands[1])
        l.append(val)
    elif commands[0]=="insert":
        ind=int(commands[1])
        val=int(commands[2])
        l.insert(ind,val)

# Enter no. of commands you have:12
# insert 0 5
# insert 1 10
# insert 0 6
# print remove 6
# append 9
# append 1
# sort
# print
# pop
# reverse
# print[6, 5, 10]
# [1, 5, 6, 9, 10]
