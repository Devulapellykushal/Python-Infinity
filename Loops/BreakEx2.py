print("*"*50)

print("while loop without break")
print("*"*50)

s="PYTHON"
i=0
while(i<len(s)):
    print(s[i])
    i=i+1
else:
    print("While Loops Else---part")
print("*"*50)
print("While loop with break")
print("*"*50)

u=0
while(u<len(s)):
    if(s[u]=='H'):
        break
    else:
        print(s[u])
        u=u+1
else:
    print("While Loops Else---part")
