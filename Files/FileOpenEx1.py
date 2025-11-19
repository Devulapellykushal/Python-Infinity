try:
    file=open("1stfiletoread","r")
    print("Type of file=",type(file))
    print("File Opened Successfully")
except FileNotFoundError:
    print("File is not found Please Check Again")