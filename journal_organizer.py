"""
read the file name
get the value of yyyy and mm from the file name (if it exists)
check if folder yyyy/mm exists - otherwise create the folder
move the file into directory yyyy/mm
repeat for all files
"""

import os, re, shutil

path = "/home/mammadu/Documents/notes/Personal/0. journal/"
files = os.listdir(path)
pattern = re.compile(r'(\d{4})-(\d{2})-(\d{2})')
for file in files:
    year, month, day = None, None, None
    match = pattern.search(file)
    if match:
        year, month, day = match.groups()
        new_dir = os.path.join(path, year, month)
        if not os.path.exists(new_dir):
            os.makedirs(new_dir)
        shutil.move(os.path.join(path, file), os.path.join(new_dir, file))

    # print(year, month, day)
# print(files)