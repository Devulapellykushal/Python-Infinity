
import sys

def findwordslength(line):
    if len(line.strip())==0:
        print("You must enter something")
    elif line.isdigit():
        print("you need enter line not numbers")
    else:
        words = line.split()
        d = dict()
        print("-" * 50)
        print("-" * 50)
        for word in words:
            d[word] = len(word)
        print("-" * 50)
        print("-----------------------------")
        for word, wordlen in d.items():
            print("\t{}--->{}".format(word, wordlen))
        print("-----------------------------")
        sys.exit()


while(True):
    line=input("Enter Line of Text:")
    findwordslength(line) # Function Call