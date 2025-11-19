# ListFiles2.py
import os
fl=os.listdir("/Users/devulapellykushalkumarreddy/PycharmProjects/Files")
print(fl)
print(fl[3].endswith(".py"))
fl.append("hey")
print(fl)
fl.insert(1,"kushal")
fl.pop()
fl.pop()
print(fl)