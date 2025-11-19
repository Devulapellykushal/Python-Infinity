s="python"
print("-"*50)
j=0
while(j<len(s)):
    print(s[j])
    j=j+1

print("-"*50)

i=0
while(i<len(s)):
    if s[i]=='h' or s[i]=='y':
        i=i+1
        continue
    print(s[i])
    i=i+1
print("-" * 50)
