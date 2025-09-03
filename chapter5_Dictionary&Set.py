# Dictionary
# dictionary : dictionary is a key value pair data collection, it is mutable , it can not contain duplicate key

# dict = {}           this is an empty dictionary
# print(type(dict))

# student = {
#     "name" : "Savitri",
#     "age" : 20,
#     "course" : "BCA"
# }
# print(student, type(student))
#in dictionary you can not access values by index you can access them by their key                          # print(student[1])
#Ex- 
# print(student["name"])
# print(student["BCA"])     # this line give error you can not search key by their value


                # Dictionary Methods 

# print(student.items())                  # .item() method gives a list of key value pair of dictionary
# print(student.keys())                   # .keys() return all keys present in a dictionary 
# student.update({"age": 21, "profession" : 'student'})               #.update() method update the values inside a dictionary, and can also add values in dictionary 
# print(student)
# print(student.get("name"))                  # .get() method is used to access the value of given key 

# difference between - >


# print(student["name"])                              print(student.get("name")) 

# this one give error if                              this method gives none if the given key is not present in the dictionary
# the given key is not present in
# dictionary

# student.clear()                                       # .clear() method removes everything from a dictionary 
# print(student)

# newStudent = student.copy()                             #.copy() method creates a shallow capy of a dictionary 
# print(newStudent)

# newStudent.pop("age")                                   # .pop() method removes the specific key from dictionary 
# newStudent.popitem()                                    # .popItem() method removes the last item from a dictionary
# print(newStudent)

# print(len(student))                                       #len() prints the length of a dictionary






                    # Set
# set = set is a well defines collection of objects,
#  non-repetative objects, 
# and it not maintain order means when you print the set it will print values misplaces,
#  it always print values in ascending order, 
# sets can store values from different data types , 
# set is immutable , 
# cannot access elements in a set by their index

# # e = set()                           #this is an empty set
# s = {2,3,5,8}                       # this is a set 
# s2 ={1,10,5,"savitri", 5,13,2,8,1,9}                 # set will removes the duplicate values, so the output is ->            {1, 3, 5, 7, 8, 9}
# print(s2)

# Set Methods =>
# s2.add(50)                                  # .add() method add value at a random place in a set
# s2.clear()                                   # .clear() empty the set, delete all values 
# se = s2.copy()                                  #.copy() returns a shallow copy of a set 
# print(s2)

                                        # difference() method returns the difference values between 2 sets 
# print(s.difference(s2))                 # this methods returns the values that are present in "s" but not in "s2"
# print(s2.difference(s))                  # this methods returns the values that are present in "s2" but not in "s"
# s2.discard("savitri")                       # .discart() method removes the given item from a set 
# print(s2)

# print(s2.intersection(s))               # .intersection() method returns the same element present in both sets 
# print(len(s2))                          #len() prints the length of a set
# s2.remove(1)                            # .remove() method removes the given item from a set 
# s2.pop()                                # .pop() removes randome item from a set 
# print(s2.union(s))                      # combine both sets and return a new set 
# print(s2-s)                             # returns the values that were present in s2 but not in s
# print(s-s2)                             # returns the values that were present in s but not in s2
# print(s2)

# print({1,10}.issubset(s2))             # .issubset() return true    
# print(s2.issuperset({1,2}))              # .issuperset() return true if the set is superset of element 


# Practice set

# Q1.

# dicti = {
#     "kamal" : "Lotus",
#     "gulab" : "rose",
#     "kursi" : "chair",
#     "aadmi" : "men",
#     "aurat" :   "women"
# }

# word = input("Enter the word you want to know the meaning of : ")
# print(dicti[word], type(dicti))                     # but it will return if the word that were being searched is not present in the dictionary

# Q2. 

# sets = set()
# n1 = input("Enter a number to enter in a set")
# sets.add(n1)
# n2 = input("Enter a number to enter in a set")
# sets.add(n2)
# n3 = input("Enter a number to enter in a set")
# sets.add(n3)
# n4 = input("Enter a number to enter in a set")
# sets.add(n4)
# n5 = input("Enter a number to enter in a set")
# sets.add(n5)
# n6 = input("Enter a number to enter in a set")
# sets.add(n6)
# n7 = input("Enter a number to enter in a set")
# sets.add(n7)
# n8 = input("Enter a number to enter in a set")
# sets.add(n8)

# print(sets, type(sets))

# Q3 .

# s4 = {18, '18'}
# print(s4, type(s4))

# Q4.

# s5 = set()
# s5.add(20)
# s5.add(20.0)
# s5.add('20')
# print(s5, type(s5), len(s5))                  # it returns 2 cause it assume int 20 and float 20.0 are equal 

# # Q5.
# set6 = {}                       # it is an empty dictionary
# print(type(set6))

# Q 6.

# dict2 = {}
# name = input("Enter name : ")
# lang = input("Enter language")
# dict2.update({name : lang})

# name = input("Enter name : ")
# lang = input("Enter language")
# dict2.update({name : lang})

# name = input("Enter name : ")
# lang = input("Enter language")
# dict2.update({name : lang})

# name = input("Enter name : ")
# lang = input("Enter language")
# dict2.update({name : lang})

# print(dict2, type(dict2))


# Q7. 
