# ============================================
# Working with File Paths
# ============================================

"""
Using the 'os' module to create directories, list files,
join paths safely, check existence, and get absolute paths.
"""

import os

# Create a new directory
new_directory = "package"
os.makedirs(new_directory, exist_ok=True)
print(f"Directory '{new_directory}' created")

# Listing files and directories
items = os.listdir(".")
print(items)

# Joining paths
dir_name = "folder"
file_name = "file.txt"

full_path = os.path.join(dir_name, file_name)
print(full_path)

# Joining with current working directory
full_path = os.path.join(os.getcwd(), dir_name, file_name)
print(full_path)

# Checking if path exists
path = "example.txt"

if os.path.exists(path):
    print(f"The path '{path}' exists.")
else:
    print(f"The path '{path}' does not exist.")

# Checking if path is a file or directory
if os.path.isfile(path):
    print(f"The path '{path}' is a file.")
elif os.path.isdir(path):
    print(f"The path '{path}' is a directory.")
else:
    print(f"The path '{path}' is neither a file nor a directory.")

# Getting the absolute path
relative_path = "example.txt"
absolute_path = os.path.abspath(relative_path)
print(absolute_path)
