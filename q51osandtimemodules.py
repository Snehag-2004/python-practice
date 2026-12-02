
import os
import time

# Create directories
path = "My_Project/assignments/task1"

os.makedirs(path, exist_ok=True)

# Current working directory
print("Current Working Directory:", os.getcwd())
print("Byte String Format:", os.getcwdb())

# Create and write file
file_path = os.path.join(path, "sample.py")

with open(file_path, "w") as f:
    f.write("print('Python Assignment')")

# Check directory
print("Directory Exists:", os.path.isdir(path))

# Calculate total file size
total_size = 0

for root, dirs, files in os.walk("My_Project"):
    for file in files:
        full_path = os.path.join(root, file)
        total_size += os.path.getsize(full_path)

print("Total Size:", total_size, "bytes")

# File timestamps
access = os.path.getatime(file_path)
modified = os.path.getmtime(file_path)

print("Access Time:", time.ctime(access))
print("Last Modified:", time.ctime(modified))

# List directory contents
print("Directory Contents:", os.listdir(path))
