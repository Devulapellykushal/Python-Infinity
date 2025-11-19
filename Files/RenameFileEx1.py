# program for renaming a file--->os.rename("old file name","new file name")
# RenameFileEx1.py
import os
try:
    os.rename("India","IndiaGod")
    print("Folder Name Renamed")
except FileNotFoundError:
    print("File Doesn't Exist")