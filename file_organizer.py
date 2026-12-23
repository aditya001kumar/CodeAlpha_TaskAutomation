import os
import shutil

# Define folder paths
source_folder = "My_Files"
destination_folder = "JPG_Images"

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Check all files in the source folder
for filename in os.listdir(source_folder):

    # Check whether the file is a JPG image
    if filename.lower().endswith(".jpg"):

        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        # Move the JPG file
        shutil.move(source_path, destination_path)

        print(filename, "moved successfully!")

print("File organization completed!")