import os

# Create folder
folder_name = "text_folder"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"Folder '{folder_name}' created!")

# Create file in folder
file_path = os.path.join(folder_name, "my_file.txt")
with open(file_path, "w") as file:
    file.write("This is a sample text file created by Python.")

# Read the file
with open(file_path, "r") as file:
    content = file.read()
    print("File content:", content)
