# def fum():
#     print("hellow")

# fum()

# types of functions
# buit in functions     -> print(), len()
# user defined functions    -> fum()

# def greet(name):
#     print(f"goodday {name}")

# greet("Savitri")

# def hello():
#     return "hey i am good"

# a = hello()
# print(a)

# hello()                           # this one didn't print anything cause when you return in a function you need to catch it


# def num(val = "great"):             # default argument method 
#     print("good day", val)


# num("well done")



# Recursion

# a function that call itself  

# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     return n * factorial(n-1)

# fact = factorial(5)
# print(fact)







# Practice Set

# # Q1.
# def largestNum(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     else:
#         return c
    
# largest = largestNum(2,5,34)
# print(largest)

# Q2.

# def tempratureFtoC(f):
#     return 5*(f-32)/9

# temp = tempratureFtoC((100))
# print(round(temp,2))            # round method round up the floating points, it takes two arguments 1. value which to round of, 2. how many floating points want 


# # Q3.
# print("hello", end="")              # end =" " prevent the print method to give a new line space 
# print("world")

# Q4.
# def sum(n):
#     if(n == 1):
#         return 1
#     return n+sum(n-1)

# sums = sum(4)
# print(sums)

# Q5.
# def patter(n):
#     if(n==0):
#         return
#     print("*" * n)
#     patter(n-1)

# patter(5)

# Q6.

# def inch_To_CM(n):
#     return n*2.54

# cm = inch_To_CM(6)
# print(cm)

# Q7.
# l = ["harry", "rohan", "shubham", "anand"]

# def remov(l, word):
#     for i in l:
#         l.remove(word)
#         return l
    
# print(remov(l, 'anand'))