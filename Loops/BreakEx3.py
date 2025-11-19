# missisippi example
s="MISSISIPPI"
c=0
print(type(c))
for ch in s:
    if ch=='I':
        c = c + 1
        if c==2:
            break
        else:
            print(ch,end="")
    else:
        print(ch, end="")



