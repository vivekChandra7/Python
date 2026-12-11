import os

from sqlalchemy import Function   
print(os.name)   


# 2. os.mkdir() Function
# This function is used to create a new directory (folder) at the given path. If the directory already exists, it will raise an error. The path should be valid and accessible.


import os  
os.mkdir("d:\\old.txt")  


# 3. os.getcwd() Function
# This function returns the current working directory (CWD).
print(os.getcwd())


# 4. os.rmdir() Function
# This function is used to remove (delete) an empty directory. 

# os.rmdir("d:\\newdir")


# 5. os.rename() Function
# This function is used to rename a file or directory. It takes the old name and new name as arguments. The file must exist.


import os  
  
# os.rename("d:\\old.txt", "d:\\new.txt")   # both must be full paths
# print("File renamed successfully")  





