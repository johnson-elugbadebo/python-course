# r = Read
# a = Append
# w = Write
# x = Create

# Read - error if it doesn't exist

# file = open("names.txt", "r")
# print("")
# print(file.read())
# print("")
# print(file.read(4))

# print("")
# print(file.readline())
# print(file.readline())

# Loop through and print each line of file
# for line in file:
#     print(line)

# file.close()

# try:
#     file = open("names_list.txt")
#     print(file.read())
# except:
#     print("The file you want to read doesn't exist")
# finally:
#     file.close()

# Append - creates the file if it doesn't exist
# file = open("names.txt", "a")
# file.write("Neil")
# file.close()

# f = open("names.txt")
# print(f.read())
# f.close()

# Write (overwrite)
# f = open("context.txt", "w")
# f.write("I deleted all of the context")
# f.close()

# f = open("context.txt")
# print(f.read())
# f.close()

# Two ways to create a new file
# 1. Opens a file for writing, creates the file if it does not exist
# f = open("name_list.txt", "w")
# f.close()

# Creates the specified file, but returns an error if the file exists
# import os

# if not os.path.exists("dave.txt"):
#     f = open("dave.txt", "x")
#     f.close()

# Delete a file

# avoid an error if it doesn't exist
# if os.path.exists("dave.txt"):
#     os.remove("dave.txt")
# else:
#     print("The file you wish to delete does not exist")

# with has built-in implicit exception handling
# close() will be automatically called
with open("more_names.txt") as f:
    content = f.read()

with open("names.txt", "w") as f:
    f.write(content)
