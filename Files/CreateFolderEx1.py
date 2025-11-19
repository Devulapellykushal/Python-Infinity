# program for creating a folder  -->we use mkdir()
#syntax:os.mkdir()
import os
try:
    os.mkdir("Dkkr//Python")
    print("Folder Created---> Verify")
except FileExistsError:
    print("File Already Exist")
