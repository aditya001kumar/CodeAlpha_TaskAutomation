# CodeAlpha Task Automation - JPG File Organizer

## Project Description
This project is a simple Python-based file organizer developed as part of the CodeAlpha Python Programming Internship.

The program automatically identifies JPG image files from a source folder and moves them into a separate destination folder.

## Features
- Automatically identifies JPG files.
- Moves JPG files into a separate folder.
- Creates the destination folder if it does not exist.
- Displays confirmation messages after moving files.
- Keeps other file types in the original folder.

## Technologies Used
- Python 3
- VS Code

## Python Modules Used
- `os` - Used for folder and file operations.
- `shutil` - Used to move files between folders.

## Project Structure

```text
CodeAlpha_TaskAutomation/
│
├── My_Files/
│   ├── photo1.jpg
│   ├── photo2.jpg
│   └── document.txt
│
├── JPG_Images/
│
├── file_organizer.py
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Open the project folder in VS Code.
3. Place JPG files inside the `My_Files` folder.
4. Run `file_organizer.py`.
5. The program will automatically move JPG files into the `JPG_Images` folder.

## Sample Output

```text
photo1.jpg moved successfully!
photo2.jpg moved successfully!
File organization completed!
```

## Learning Outcomes
Through this project, I learned:
- How to work with Python's `os` module.
- How to move files using the `shutil` module.
- How to automate basic file management tasks.
- How to use loops and conditional statements in Python.

## Internship
Developed as part of the CodeAlpha Python Programming Internship.
