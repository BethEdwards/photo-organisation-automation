import os, shutil #File handling
import filecmp #File comparisons
import filetype #Filetype detection
from PIL import Image #Image processing & EXIF data
from pathlib import Path #Modern file paths

#Folder path - enter src and dst here
directory_src = r"C:/Path/To/Input/Photos" #Placeholder for input folder
directory_dst = r"C:/Path/To/Output/Sorted_Photos" #Placeholder for out folder

corrupt_files = []

#Function - get absolute file paths
def absoluteFilePaths(directory):
    for dirpath,_,filenames in os.walk(directory):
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
        print(file)
        try:
            exif = Image.open(file)._getexif()  #Try to open and check file is an image & not corrupt
        except:
            global corrupt_files
            corrupt_files.append(file)
            exif = False
        if not exif or 36867 not in exif:  #36867 is EXIF code for date created
            return False
        return exif[36867]
    return False

#Function - check if file already exists
def fileCopy(file, file_dst, count):
    if os.path.isfile(file_dst):
        if not filecmp.cmp(file, file_dst, shallow=True):
            count += 1
            tmp = Path(file_dst)
            file_dst = tmp.with_stem(tmp.stem + "_Duplicate_" + str(count))  #Rename duplicate file
            if os.path.isfile(file_dst):
                print(file_dst)
                return fileCopy(file, file_dst, count)
            return file_dst
        return True
    return file_dst

#Loop - check creation date for all files in dir and sub_dir
for file in absoluteFilePaths(directory_src):
    name = Path(file).name
    exif_check = get_date_taken(file)
    if exif_check != False:
        date = exif_check[0:10]
        file_dst = os.path.abspath(os.path.join(directory_dst + "\\" + date[0:4] + "\\" + date[5:7] + "\\" + name))
        os.makedirs(os.path.dirname(file_dst), exist_ok=True)  #Create folder if it doesn't exist
        file_copy = fileCopy(file, file_dst, 0)
        if file_copy != True:
            shutil.copy2(file, file_copy)  
        
    else:
        file_dst = os.path.abspath(os.path.join(directory_dst + "\\Unknown\\" + name))
        os.makedirs(os.path.dirname(file_dst), exist_ok=True)
        shutil.copy2(file, file_dst)

print("Done")
print("Corrupt Files:")

for file in corrupt_files:
    print(file + '\n')