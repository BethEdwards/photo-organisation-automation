import os #File handling
import filecmp #File comparisons
import filetype #Filetype detection
from PIL import Image #Image processing & EXIF data
from pathlib import Path #Modern file paths

#Destination folder path (update as required)
directory_dst = r"C:/Path/To/Output/Sorted_Photos" #Placeholder for out folder

#Store any corrupt files found during processing
corrupt_files = []

#Function - get absolute file paths (including subdirectories)
def absoluteFilePaths(directory):
    for dirpath, _, filenames in os.walk(directory):
        for f in filenames:
            yield os.path.abspath(os.path.join(dirpath, f))
    
#Function - check if file is an image
def is_image(file_name):
    if filetype.is_image(file_name):
        return True
    return False

#Function - get creation date from image EXIF data
def get_date_taken(file):
    if is_image(file):
        try:
            #Attempt to open image and read EXIF data (checks file is not corrupt)
            exif = Image.open(file)._getexif()
        except:
            global corrupt_files
            corrupt_files.append(file)
            exif = False

        #36867 = EXIF tag for DateTimeOriginal
        if not exif or 36867 not in exif:
            return False

        return exif[36867]
    return False

#Function - check if file already exists and handle duplicates
def fileCopy(date, file, file_dst, count):
    if os.path.isfile(file_dst):
        #Check if source and destination files are identical
        if not filecmp.cmp(file, file_dst, shallow=True):
            count += 1
            tmp = Path(file_dst)

            #Update filename: date_number.extension
            file_dst = tmp.with_stem(tmp.stem + str(count))

            if os.path.isfile(file_dst):
                return fileCopy(date, file, file_dst, count)

            return file_dst
        return True
    return file_dst

#Loop - process all files in directory and subdirectories
for file in absoluteFilePaths(directory_dst):
    file = Path(file)

    #Skip files already renamed (starting with date or "Unknown_")
    if not (file.stem.startswith("Unknown_") or file.stem[0:8].isdigit()):

        #Get EXIF date
        exif_check = get_date_taken(file)

        if exif_check != False:
            #Extract date (YYYY:MM:DD → first 10 chars)
            date = exif_check[0:10]

            #Check for duplicates / prepare new filename
            file_copy = fileCopy(date, file, file, 0)

            if file_copy != True:
                print("file copy: " + str(file_copy))

        else:
            #Rename file if no EXIF date found
            new_name = Path(file.parent, f"Unknown_{file.stem}{file.suffix}")
            print(new_name)
            file.rename(new_name)

print("Done")
print("Corrupt Files:")

#Output list of corrupt files
for file in corrupt_files:
    print(str(file) + '\n')