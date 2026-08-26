from pathlib import Path
import shutil


# -----------------------------------------
# Find a unique filename
# -----------------------------------------
def get_unique_destination(destination):
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = f"{destination.stem}_{counter}{destination.suffix}"
        new_destination = destination.parent / new_name

        if not new_destination.exists():
            return new_destination

        counter += 1


# -----------------------------------------
# Program Title
# -----------------------------------------
print("=" * 40)
print("       PYTHON FILE ORGANIZER")
print("=" * 40)
print()


# -----------------------------------------
# Get folder path from user
# -----------------------------------------
folder_path = input("Enter the folder path to organize: ")

folder = Path(folder_path)


# -----------------------------------------
# Validate folder
# -----------------------------------------
if not folder.exists():
    print("Error: The folder does not exist.")
    exit()

if not folder.is_dir():
    print("Error: The path is not a folder.")
    exit()


# -----------------------------------------
# File extensions
# -----------------------------------------
image_extensions = [
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".webp", ".svg"
]

document_extensions = [
    ".pdf", ".doc", ".docx", ".txt",
    ".xls", ".xlsx", ".ppt", ".pptx",
    ".csv"
]

video_extensions = [
    ".mp4", ".mkv", ".avi", ".mov",
    ".wmv", ".flv"
]

audio_extensions = [
    ".mp3", ".wav", ".aac",
    ".flac", ".ogg", ".m4a"
]


# -----------------------------------------
# Start organizing
# -----------------------------------------
print("\nFile Categories:")

file_count = 0

for file in folder.iterdir():

    if file.is_file():

        file_count += 1

        extension = file.suffix.lower()

        # Images
        if extension in image_extensions:
            category = "Images"

        # Documents
        elif extension in document_extensions:
            category = "Documents"

        # Videos
        elif extension in video_extensions:
            category = "Videos"

        # Audio
        elif extension in audio_extensions:
            category = "Audio"

        # Unknown files
        else:
            category = "Others"


# -----------------------------------------
        # Create category folder
        # -----------------------------------------
        category_folder = folder / category

        category_folder.mkdir(exist_ok=True)


# -----------------------------------------
        # Create destination path
        # -----------------------------------------
        destination = category_folder / file.name


# -----------------------------------------
        # Handle duplicate filenames
        # -----------------------------------------
        destination = get_unique_destination(destination)


# -----------------------------------------
        # Move file
        # -----------------------------------------
        shutil.move(str(file), str(destination))


# -----------------------------------------
        # Display result
        # -----------------------------------------
        print(file.name, "->", category)


# -----------------------------------------
# Final summary
# -----------------------------------------
print("\n" + "=" * 40)
print("File organization completed successfully!")
print(f"Total files organized: {file_count}")
print("=" * 40)