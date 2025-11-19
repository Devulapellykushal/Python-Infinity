# program for demonstrating continue statement
print("---------------------------------------")

s="PYTHON"
for ch in s:
    print(ch)
else:
    print("For loop-------else part")

print("---------------------------------------")
for ch in s:
    if ch=='T':
        continue
    print(ch)
else:
    print("For loop-------else part")
print("---------------------------------------")
