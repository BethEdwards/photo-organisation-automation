# Photo Organisation Automation

## Overview
This Python project demonstrates automating the organisation of image files using EXIF metadata. It processes a collection of photos, extracts the date taken, and performs two key tasks: renaming files and organising them into a structured folder hierarchy.

> **Note:** Input/output paths are placeholders. No personal images are included. This project is intended to showcase Python automation and file handling skills.

---

## Skills Demonstrated
- File handling and directory traversal (`os`, `pathlib`)  
- Image processing and metadata extraction (`PIL`, EXIF data)  
- Data validation and error handling (corrupt/missing metadata)  
- Automated file renaming and organisation  
- Duplicate detection and handling (`filecmp`)  
- Real-world automation of repetitive tasks  

---

## How it Works

### 1. Rename Script (`rename_photos.py`)
- Iterates through all files in a directory and subdirectories  
- Checks if files are valid images  
- Extracts the date taken from EXIF metadata  
- Identifies corrupt or unsupported files  
- Prepares files for consistent naming based on date  

### 2. Organisation Script (`organise_photos.py`)
- Reads image files and extracts EXIF date information  
- Creates a structured folder hierarchy (Year/Month)  
- Copies files into the appropriate folders  
- Handles duplicate files by appending a suffix  
- Moves files without metadata into an `Unknown` folder  

---

## Example Output Structure
```text
Sorted_Photos/
📁 2023/
   📁 07/
      📄 image1.jpg
      📄 image2.jpg
📁 2024/
   📁 01/
      📄 image3.jpg
📁 Unknown/
   📄 image_unknown.jpg
```

## Notes
- File paths are placeholders and should be updated before use.  
- Some images may not contain EXIF data and will be handled separately.  
- Corrupt files are logged during processing.  
- Designed as a personal automation project to demonstrate practical scripting skills.  

---

## Future Improvements Ideas
- Combine both scripts into a single workflow.  
- Improve logging and error handling.  
- Add support for additional metadata fields.  
- Rebuild the solution in PowerShell for cross-platform automation.  