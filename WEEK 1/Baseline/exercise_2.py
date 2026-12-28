#Exercise 2 – File and Folder Operations

import os

# Create a folder
folder_name = "MyProject"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Folder created successfully")

# Create a text file inside the folder
file_path = os.path.join(folder_name, "details.txt")

with open(file_path, "w") as file:
    file.write("ISRO Week 1 Project\n")
    file.write("Learning Python File Operations\n")
    file.write("Practising file handling using Python")

print("Data written successfully")

# Read and display file contents
with open(file_path, "r") as file:
    content = file.read()

print("\nFile Contents:")
print(content)

# Rename the file
new_file_path = os.path.join(folder_name, "project_info.txt")

os.rename(file_path, new_file_path)

print("\nFile renamed successfully")
print("New file name: project_info.txt")