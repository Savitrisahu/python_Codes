                    # Lists

# List : lists are containers that used to store values of different data types
# lists = ["savitri", 20, 'BCA', 80.00 ]
# print(lists)

# li = [2,43,5,99,65]
# print(lists[3])
# lists[1] = 21           # lists are mutable means you can made changes in lists 
# print(lists)

# lists slicing- we can do slicing and skipping in lists just like we do it in strings

# print(lists[1:3])
# print(lists[0:4:2])


# lists Methods - this methods change the existing list

# lists.append(5.4)       # appen() method add a value at the end of list
# lists.reverse()       # reverse() method just reverse the list upside down , not in assending or descending order, and it woeks on strings and all types of data types
# lists.insert(4,"hindi") # insert() method add value at the first given index      
# lists.pop(3)            # pop() method removes the value at the given index
# lists.remove("hindi")   # remove() method remove the given value inside the function
# print(lists)

# li.sort()                   # sort() method sort the lists with numbers, not work with strings 
# print(li)



            # Touple
# touple : touple is an immutable collection of multiple data types

# t = (2, "femal", 5.4,True,45,76,353,67886,43,45)          # this is a touple
# print(type(t))
# print(t)

# t[3] = "hindi"                                          # this gives error, can not do that 

# t1 = ()                         # this is an empty touple
# t2 = (1)                        # this is not a single value touple, python identifies it as an integer
# print(type(t2)) 
# t3 = (2,)                       # this is a single value touple 


# touple methods 
# n = t.count(45)                 #count() method gives the no. of occurances of a given value in a touple
# n = t.index(45)                     #index() method gives the index of given values, the first occurance
# print(n)

# concatinatedT = t+t3            # the "+" concatinate operator or method concate two touples and add the 2nd touple at the end of the first touple, and return a new touple
# print(concatinatedT)

# t4 = (3,6,9,12,15)
# newt4 = t4*3                    #this method make the no. of copies of the selected touple and return a new touple
# print(newt4)
# print(9 in t4)                  #by using this method we check that the given value in present or not in the selected touple, true & false, not return a new touple 
# print(len(t4))                  # this method prints the length of a touple
# print(min(t4))                      # this method prints the smallest value of your touple
# print(max(t4))                       # this method prints the largest value of your touple

#slicing and skipping values can be done in touples, always return a new touple
# print(t4[1:5])
# print(t4[0:5:2])

# t5 = [4,8,12]
# a,b,c = t5                          # this method works as adestructuring, it assigns the values of a touple to variables, called unpacking
# print(a,b,c)





# Practice Set

# Q1.
# fruits = []
# fruits.append("kivi")
# fruits.append("orange")
# fruits.append("guava")
# fruits.append("papaya")
# fruits.append("mango")
# fruits.append("banana")
# fruits.append("apple")
# print(fruits)

# Q2.
# marks = [24,65,84,72,58,67]
# marks.sort()
# print(marks)

# Q3.
# t = (3,8)
# t[1] = 5
# print(t)                #proved that touple cannot be changes

# Q4
# l = [2,4,6,8]
# print(sum(l))           # sum() is a method that sum all the values inside list or any other like touple


# Q5
# a = (7,0,8,0,0,9)
# print(a.count(0))