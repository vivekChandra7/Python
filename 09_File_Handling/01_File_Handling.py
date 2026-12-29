# Python supports file handling, which allows users to read from and write to files easily. File handling is important when we need to store data permanently

# We need file handling for various purposes such as:

# We can safely save our data even after the program terminates.
# We can access various types of files, like .txt, .json, and .csv files.
# Without using a lot of memory, we can manage large files much efficiently.
# Using the file handling, we can automate various tasks such as reading configs or saving the output.


# Open a file
# Read or write - which is a performing operation
# Close the file

# r - Read - Default value. Opens a file for reading, error if the file does not exist
# w - Write - Opens a file for writing, creates the file if it does not exist
# a - Append - Opens a file for appending, creates the file if it does not exist
# r+ - Read and Write - Opens a file for both reading and writing, error if the file does not exist


# WRITE first (use "w")
fileptr = open("file.txt", "w")
fileptr.write("Hello\n")
fileptr.write("Hello vivek\n")
fileptr.write("Line three\n")
fileptr.close()

# READ after (use "r")
print("Reading the file line by line")
fileptr = open("file.txt", "r")
print(fileptr.readline())   # Hello
print(fileptr.readline())   # Hello vivek
print(fileptr.readline())   # Line three
fileptr.close()

print("##########################################################################")

# 1 --> Writing a File (do this FIRST so the file exists before reading)
# Mode "w" creates a new file if it doesn't exist, or overwrites it if it does.
with open("geek.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("File handling is easy with Python.")
print("File written successfully")

# 2 --> Closing a File
# file.close() releases system resources and ensures changes are saved.
file = open("geek.txt", "r")
file.close()

# 3 --> Checking File Properties
f = open("geek.txt", "r")
print("Filename:", f.name)
print("Mode:", f.mode)
print("Is Closed?", f.closed)
f.close()
print("Is Closed?", f.closed)

# 4 --> Reading a File
# file.read() reads the entire content of the file.
file = open("geek.txt", "r")
content = file.read()
print(content)
file.close()