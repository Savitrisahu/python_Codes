import os

dirpath = 'D:/'                     #can write any directory name for accessing content in it
contents = os.listdir(dirpath)

for item in contents:
    print(item)
