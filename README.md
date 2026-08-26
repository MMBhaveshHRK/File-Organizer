# Python File Organizer

## Project Description

The Python File Organizer is a Python-based project that helps users organize files in a specified directory.

The program scans the selected folder, identifies files based on their extensions, creates appropriate category folders, and moves the files into their respective folders.

## Features

- Accepts a folder path from the user.
- Checks whether the specified folder exists.
- Checks whether the given path is a folder.
- Identifies different types of files.
- Creates category folders automatically.
- Moves files into the appropriate category folders.
- Handles unknown file types using an `Others` folder.
- Handles duplicate filenames without overwriting existing files.
- Displays the category of each organized file.
- Displays the total number of files organized.

## File Categories

The project currently supports the following categories:

### Images

Supported extensions:

- `.jpg`
- `.jpeg`
- `.png`
- `.gif`
- `.bmp`
- `.webp`
- `.svg`

### Documents

Supported extensions:

- `.pdf`
- `.doc`
- `.docx`
- `.txt`
- `.xls`
- `.xlsx`
- `.ppt`
- `.pptx`
- `.csv`

### Videos

Supported extensions:

- `.mp4`
- `.mkv`
- `.avi`
- `.mov`
- `.wmv`
- `.flv`

### Audio

Supported extensions:

- `.mp3`
- `.wav`
- `.aac`
- `.flac`
- `.ogg`
- `.m4a`

### Others

Files with extensions that are not included in the above categories are moved to the `Others` folder.

## Technologies Used

- Python
- pathlib
- shutil

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

```text
python file_organizer.py