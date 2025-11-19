s=input("Enter Text:")
for ch in s:
    if ch in ['a','e','i','o','u']:
        continue
    else:
        print(ch,end=',')