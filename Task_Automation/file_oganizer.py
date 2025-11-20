import os
import shutil

def organize_images():
    print("Image File Organizer")
    
    # Get source folder
    source = input("Enter folder path to organize: ")
    
    if not os.path.exists(source):
        print("Folder doesn't exist!")
        return
    
    # Create destination folder
    dest = os.path.join(source, "organized_images")
    if not os.path.exists(dest):
        os.makedirs(dest)
    
    # Move jpg files
    moved = 0
    for file in os.listdir(source):
        if file.lower().endswith('.jpg'):
            shutil.move(os.path.join(source, file), os.path.join(dest, file))
            moved += 1
            print(f"Moved: {file}")
    
    print(f"\nDone! Moved {moved} jpg files to {dest}")

if __name__ == "__main__":
    organize_images()