import sys
def wordlength():
    s=input("Enter a line:").strip().split()
    for v in s:
        print(" {} ------> {} ".format(v,len(v)))
# main program
while True:
    wordlength()
