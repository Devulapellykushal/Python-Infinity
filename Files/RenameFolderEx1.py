# program for renaming a folder--->os.rename("old folder name","new folder name")
# os.rename("old file name","new file name")
# RenameFolderEx1.py
import os
try:
    os.rename("India","IndiaGod")
    print("Folder Name Renamed")
except FileNotFoundError:
    print("File Doesn't Exist")