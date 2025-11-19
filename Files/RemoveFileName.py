# program for removing file name
# os.remove(FileName)
import os
try:
    os.remove("kvr1.data")
    print("File Name Removed")
except FileNotFoundError:
    print("File Not Found")
