# strings
# strings are immutable, you can not change existing string , but you can return a new string with made changes 
# every method applied on strings return a new string

# month = "August"
#  month[2] = "f"     # this is not valid for strings, you can not reassign like that

# name = "savitri"
# surname = 'sahu'
# fullName = '''Savitri Sahu'''

# print(name, surname, fullName)

# print(len(fullName))            # method to get the length of a string



# slicing - means getting a part of string by slicing it 
#   syntax - 
#               var = name[star_index : end_index]

# myName = fullName[0:8]      # print string from index 0 to 8-1
# print(myName)

# print(fullName[4])




# Negative Slicing 

# myNegativeName = fullName[-4:-1]      # this is negative slicing of a string , and print the name from reverse 
# this both lines return same 
# myNegativeName = fullName[1:4]
# print(myNegativeName)

# print(fullName[:5])  it means start from 0 to 5   [0:5]
# print(fullName[0:])     and it means start from 0 and end at the end  [0: end_index]



# skipping values

# word = "amazing"

# word2 = word[1:6:2]     # [starting_index : ending_index : skipping_chars(skippping_chars-1)]      here skipping no. is 2 but it doesn't mean you skip 2 chars always if there is written 2 means 1, always num1- is the value
# print(word2)
# print(word[0:len(word)])    # this also works as a [0: end_index]

# string Methods
# name = "       Savitri      "
# print(name.endswith("ri"))      # return true
# print(name.endswith("w"))       # return false

# print(name.startswith("sa"))        # return false cause it is case sensitive
# print(name.startswith("Sa"))        # return true
# print(name.startswith("ja"))        # return false 

# print(name.capitalize())            # turn first character of string into capital 
# print(name.upper())                   # convert whole string into upper case
# print(name.lower())                     # convert whole string into lower case

# num = 123
# newNum = str(num)                   # this can convert any data type into string
# print(type(newNum))                 # this method is used to know the data type of any variable

# intro = 'hey my name is savitri and i am a BCA 3rd year student savitri savitri , "jobless" '
# print(intro.title())                # this method capitalize the first character of each word in the string 

# print(name.strip())                    # this method removes the extra white spaces from a string
# print(intro.strip())                    # only removes unnecessary white spaces not normal white spaces 
# print(name.find("vi"))                  # it will return the index of value you are searching 
# print(intro.replace("savitri", "savi"))     # this method replace the first given word by second given word


# escape sequence characters
# print("hey happy new year \n to you all ")          #\n is used for a new line
# print("hey happy new year \t to you all ")          #\t is used for a tab space
# print("hey happy new year \"to you all\" ")          # \" \" is used for adding " " or' ' inside a quotted string 
# print("hey happy new year \\ to you all ")          #\\ is used for adding a \ in string 
# print("hey happy new yea\'r to you all ")          #\' is used for adding a ' in string 

# Practice chapter 3

# Q1.->
# name = input("Enter your name")
# print("Good afternoon ",name)
# print(f"Good Afternoon {name}")         # this is called f string which is used as js template literal, we can put variables inside { }

# Q2. ->
# letter = " dear name\n you are selected! \n date"
# print(letter.replace("name", "Savitri").replace("date", "8-15-2025"))       # this is called chaining

# Q3. ->
# str = "i am a good  girl"
# print(str.find("  "))       # this one return the index of double space, but only the first occurance, but if return -1 means not found the value you were searching

 # Q4
# print(str.replace("  ", " "))



