import string
n=int(input())
m=int(input())
alphabet=ord('A')
for i in range(1,n+1):
    for j in range(1,m+1):
        if i==1 or j==1 or i==n or j==m:
            print("*\t",end='')
        else:  # For the inner portion, print spaces
            print(chr(alphabet) + "\t", end='')  # Convert ASCII to character
            alphabet += 1  # Move to the next alphabet
            if alphabet > ord('Z'):  # Loop back to 'A' after 'Z'
                alphabet = ord('A')
    print(" ")
