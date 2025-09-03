# g = open("fil1.txt")                # in file open() method it takes two arguments 1. fileName, 2. mode. and by default it is read
# g = open("fil1.txt", "r")               # both lines do the same thing 
# data = g.read()
# print(data)
# g.close()


# f = open("myfile.txt", "w")
# content = "hey this is a method to create a file dynamically in py but remember to select the mode 'w' for file creation, and it also used for normally opening a file"
# f.write(content)
# f.close()

# f2 = open("myfile.txt")
# # lines = f2.readlines()                # this method prints a list containg each line as a list item, and it's return type is list

# lines2 = f2.readline()                  # this line prints the first line from the file, and it return type as string
# print(lines2, type(lines2))

# lines3 = f2.readline()                  # this line prints the 2nd line from the file
# print(lines3, type(lines3))
# f2.close()


# file Methods
# 1. open()          used for both read menas open an exsiting file and creating a new file, by just changing mode, with file name
# 2. .read()         this method is used to read content from a file
# 3. .close()        this method is used to close an open file, and it is compulsary after opening a file
# 4..readlines()     this method is used to read lines of content inside a file, and it returns content in a form of list, each line is a new item  
# 5. .readline()    this method is used to print single line content from the file, it only prints 1 line
                    # if there isn't any line left it prints blank space 
# 6. open("folder/")        this will used to create a folder
# 7. .write("")         by doing this the content inside a file will remove, means clear file data

# str2 = "\n i am a new string................"
# f3 = open("fil1.txt", "a")
# f3.write(str2)
# f3.close()

# Modes for opening a file

#  "r" = read
# "w" = write
# "a" = open for appending - append means adding a content at the last of the file, and everytime you run the code it keep inserting 
#  "+"  = open for updating
# "rb"  = a mode that will open a file for read in binary mode
# "rt" =    it will open a file to read in text 


# with statement        this statement close the opened file automatically, so we don't need to close the file explicitly everytime

# with open("fil1.txt", "w") as jh:         # we can not perform both read and write operation on file at a same time, we done opeartion based on the mode of file
#     print(jh.read())

    # jh.write("hey this is a new world")

# ***********************************************************************************************************************************************************************
# Practice Set

# Q1.
# with open("poems.txt", "r") as f:
#     poem = f.read()
#     print(poem)
    
    
# if("twinkle" in poem):
#     print("found the word 'twinkle'")
# else:
#     print("not found the word 'twinkle'")


# Q2.
# import random
# def game():
#     print("you are playing the game ")
#     score = random.randint(1,20)
   
#     with open("highScore.txt", "r") as f:
#         hscore = f.read()
#         if(hscore!= ""):
#             hscore = int(hscore)
#         else:
#             hscore = 0

#     print(f"you'r score is : {score}")
#     if(score> hscore):
#         with open("highScore.txt", "w") as f:
#             f.write(str(score))
#     return score 
# game()

# Q3.
# def generateTable(n):
#     table = ""
#     for  i in range(1,11):
#         table+= f"{n} * {i} = {n*i}\n"
    
#     with open(f"tables/tableFile{n}.txt", "w") as f:
#         f.write(table)

# for i in range(2,21):
#     generateTable(i)


# Q4.

# word = "donkey"
# with open("donkeyFile.txt", "r") as f:
#     content = f.read()

# newContent = content.replace(word, "######")

# with open("donkeyFile.txt", "w") as f:
#     f.write(newContent)


# # Q5.
# words = ["donkey", "dog", "kutta"]
# with open("donkeyFile.txt", "r") as f:
#     content = f.read()

# for word in words:
#     content = content.replace(word, "#"*len(word))

# with open("donkeyFile.txt", "w") as f:
#     f.write(content)


# Q6.
# word = "python"
# with open("log.txt", "r") as f:
#     content1 = f.read()

# if(word in content1):
#     print("found the word python")
# else:
#     print("this file does not contain python word")


# Q7.
# word = "python"
# with open("log.txt", "r") as f:
#    lines = f.readlines()
# lineno = 1
# for line in lines:
#    if(word in line):
#     print(f"found the word python in line : \n  {line}")
#     break
#     lineno += 1

#    else:
#     print("this file does not contain python word")


# Q8.
# with open("copy1.txt") as f:
#     content = f.read()

# with open("copy2.txt", "w") as f2:
#     f2.write(content)


# # Q9.
# with open("copy1.txt") as f:
#     content = f.read()

# with open("copy2.txt") as f2:
#    content2 = f2.read()

#    if(content == content2):
#        print("the both files contain the same data")
#    else:
#        print("no the files do not contain the same data")
   

# Q10
# with open("copy2.txt", "w") as f2:
#     f2.write("")

# Q11.

# with open("copy1.txt") as f:
#     content = f.read()

# with open("renamed.txt", "w") as f2:
#     f2.write(content)