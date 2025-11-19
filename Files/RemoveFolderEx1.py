# program for removing a folder--->we use rmdir()
# syntax:os.rmdir()
import os
try:
    os.rmdir("1")
    print("File Removed")
except OSError:
    print("Ensure the folder donot have any Sub Folders")