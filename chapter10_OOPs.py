# programming approaches 
# 1. function approach
# 2. oop approach

# simple class and object example

# class Employee:
#     name = "person"
#     age = 20                            # this is a class attribute cause it direclty belongs to class not to object
#     salaray = 100000

# savi = Employee()
# savi.name = "savitri"                   # this is an instance (object) attribute cause it directly belongs to the class
# print(savi.name, savi.age, savi.salaray)

# manto = Employee()
# manto.name = "Mantora"
# print(manto.name, manto.age, manto.salaray)                 # here manto.name will print mantora menas instance attribute

#  after both assigning name in object declaration and class attribute, the instace attribute take preference over class attribute
# preference -> 
# instance attribute > class attribute



# class Student:
#     course = "BCA"

#     def greet(self):                    # everytime while declaring a method in class you have to pass a self in it without it it will give error 
#         print("good morning")
#     def getName(self, name):
#         print("my name is ", name)

#     @staticmethod                       # by making any method we do not give it to self object 
#     def goodbye():
#         print("good bye")


# savitri = Student()
# savitri.greet()
# savitri.getName("trivisa")
# savitri.goodbye()

# why without passing self it will give error 
# because when we create object and call any method it will actually called like -> 
# Student.getName(savitri)



#  any method starting with underscores _ called dunder methods 


# constructor

# class greeting:
#     def __init__(self):             # it is a constructure also called dunder method
#         print("hello everyone")

# day1 = greeting()

# class teacher:
    # names = ""
    # subjects = ""                                       # all this is a first method to do it
    # salarys = ""   
    # def __init__(self, names, subjects, salarys):
    #     self.n = names
    #     self.sub = subjects
    #     self.sal = salarys

#      def __init__(self, name, subject, salary):         # second way to do it
#         self.n = name
#         self.sub = subject
#         self.sal = salary

# savitri = teacher("savitri", "js", "150000")
# print(savitri.n, savitri.sub, savitri.sal)



# Practice Set

# Q1.

# class Programmer:
#     company = "microsoft"
#     def __init__(self, name, salary, pincode):
#         self.name = name
#         self.salary = salary
#         self.pincode = pincode

# savitri = Programmer("savitri", 150000, 492013)
# print(savitri.name, savitri.salary, savitri.pincode)


# Q2.
# class Calculator:
#     def __init__(self, num):
#         self.n = num
    
#     def square(self):
#         print(f"the square is {self.n*self.n}")

#     def cube(self):
#         print(f"the cube is {self.n*self.n*self.n}")

#     def squareRoot(self):
#         print(f"the squareRoot is {self.n**1/2}")

# calc = Calculator(5)
# calc.square() 
# calc.cube()
# calc.squareRoot()

# Q3.
# class Demo:
#     a = 5               # class attribute

# d =Demo()
# print(d.a)
# d.a = 8                 # instance attribute, it looks like it change(update) the class attribute but no -> 
# print(d.a)              # it's printing instance attribute
# print(Demo.a)           # here when we print it with class name it still print the value of class attribute not instance attribute


# Q4.

# class Demo:
#     a = 5
#     @staticmethod
#     def hellow():
#         print("hellow")               

# d =Demo()
# print(d.a)
# d.a = 8                
# print(d.a)  
# d.hellow()

# Q5.

# from random import randint
# class Train:

#     def __init__(self, trainno):
#         self.trainno = trainno
#     def bookTicket(self, froM, to):
#         print(f"ticket is booked for {self.trainno} from {froM} to {to}")

#     def getStatus(self):
#         print(f"train no {self.trainno} is running on time ")
        
#     def getFair(self, froM, to):
#         print(f"get the info of trainno {self.trainno} which is running from {froM} to {to} {randint(255, 55555)}")

# t = Train(554545)
# t.bookTicket("raipur", "kendri")
# t.getStatus()
# t.getFair("raipur", "kendri")

# Q6.
# class goodMorning:
#     def morning(num):# we can replace self with any other variable, but we have to keep the same name in one block, if num so in that particular block use only num as a self
#         print("hellow good morning")

# gm = goodMorning()
# gm.morning()