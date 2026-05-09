import os
import shutil

# Folder to organize
source_folder = input("Enter folder path to organize: ")

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"],
    "Code": [".py", ".java", ".cpp"],
}

def move_file(file_path, destination_folder):
    # Create destination folder if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)

    filename = os.path.basename(file_path)
    name, extension = os.path.splitext(filename)

    destination_path = os.path.join(destination_folder, filename)

    counter = 1

    # Handle duplicate files
    while os.path.exists(destination_path):
        new_filename = f"{name}({counter}){extension}"
        destination_path = os.path.join(destination_folder, new_filename)
        counter += 1

    shutil.move(file_path, destination_path)

    print(f"Moved: {filename} → {destination_folder}")

# Organize files
for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    _, extension = os.path.splitext(filename)

    moved = False

    for folder_name, extensions in file_types.items():
        if extension.lower() in extensions:
            destination_folder = os.path.join(source_folder, folder_name)
            move_file(file_path, destination_folder)
            moved = True
            break

    # Uncategorized files
    if not moved:
        other_folder = os.path.join(source_folder, "Others")
        move_file(file_path, other_folder)

print("Files organized successfully!")