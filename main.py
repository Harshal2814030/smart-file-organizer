import os
import shutil

# Folder path
source_folder = input("Enter folder path: ")

# File categories
file_types = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Code": [".py", ".java", ".cpp"],
    "Archives": [".zip", ".rar"]
}

# Organize files
for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()

        moved = False

        for folder, extensions in file_types.items():
            if extension in extensions:
                folder_path = os.path.join(source_folder, folder)

                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)

                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved {file} -> {folder}")
                moved = True
                break

        if not moved:
            other_folder = os.path.join(source_folder, "Others")

            if not os.path.exists(other_folder):
                os.makedirs(other_folder)

            shutil.move(file_path, os.path.join(other_folder, file))
            print(f"Moved {file} -> Others")

print("Organization Complete!")