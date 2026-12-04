# Problem Statement
# Write a Python program using the os module to manage files and folders.

# Your program should perform the following operations:
# 1. Display the operating system name and current working directory.
# 2. Create a new folder.
# 3. Create a file inside the folder.
# 4. List the contents of the folder.
# 5. Check whether a path exists and whether it is a file or a folder.
# 6. Display the size of the file.
# 7. Rename the file.
# 8. Delete the file and the folder.
# 9. Handle errors such as an existing folder or a missing file.

# OS Module - File and Folder Management System

import os

folder = "os_demo"
old_file = os.path.join(folder, "notes.txt")
new_file = os.path.join(folder, "student_notes.txt")

try:
    # Operating system name and current directory
    print("OS Name:", os.name)
    print("Current Directory:", os.getcwd())

    # Create a folder (raises an error if it already exists)
    os.mkdir(folder)
    print("\nFolder created:", folder)

    # Create a file inside the folder
    with open(old_file, "w") as file:
        file.write("Learning the os module in Python\n")
    print("File created:", old_file)

    # List folder contents
    print("Folder Contents:", os.listdir(folder))

    # Check path
    print("\nDoes the file exist?", os.path.exists(old_file))
    print("Is it a file?", os.path.isfile(old_file))
    print("Is it a folder?", os.path.isdir(folder))

    # File size
    print("File Size:", os.path.getsize(old_file), "bytes")

    # Rename the file
    os.rename(old_file, new_file)
    print("\nFile renamed to:", new_file)
    print("Folder Contents:", os.listdir(folder))

    # Delete the file and the folder
    os.remove(new_file)
    os.rmdir(folder)
    print("\nFile and folder deleted successfully!")

except FileExistsError:
    print("Error: The folder 'os_demo' already exists. Remove or rename it first.")

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

except Exception as e:
    print("An error occurred:", e)
