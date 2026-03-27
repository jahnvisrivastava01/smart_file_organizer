import os
import shutil

moved_count = 0

folder_path=input("Enter file path to organize:")

if not os.path.exists(folder_path):
    print("folder does not exists!")
    exit()

files = os.listdir(folder_path)

print("files found:",files)

folders={
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Code": [".py", ".java", ".cpp", ".js"],
    "Others": []

}

for folder_name in folders.keys():
    folder_full_path=os.path.join(folder_path,folder_name)

    if not os.path.exists(folder_full_path):
        os.makedirs(folder_full_path)
        print(f"Created folder: {folder_name}")


for file in files:
    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):
        continue

    file_ext = os.path.splitext(file)[1].lower()
    moved = False

    for folder_name, extensions in folders.items():
        if file_ext in extensions:
            dest_folder = os.path.join(folder_path, folder_name)
            dest_path = os.path.join(dest_folder, file)

            
            count = 1
            filename, extension = os.path.splitext(file)

            while os.path.exists(dest_path):
                new_name = f"{filename}_{count}{extension}"
                dest_path = os.path.join(dest_folder, new_name)
                count += 1

            shutil.move(file_path, dest_path)
            moved_count += 1
            print(f"Moved {file} → {folder_name}")
            moved = True
            break

    if not moved:
        dest_folder = os.path.join(folder_path, "Others")
        dest_path = os.path.join(dest_folder, file)

        count = 1
        filename, extension = os.path.splitext(file)

        while os.path.exists(dest_path):
            new_name = f"{filename}_{count}{extension}"
            dest_path = os.path.join(dest_folder, new_name)
            count += 1

        shutil.move(file_path, dest_path)
        print(f"Moved {file} → Others")

        print("\n✅ Organizing Complete!")
        print(f"Total files moved: {moved_count}")