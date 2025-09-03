# in python there is 3 types of inheritance -> 
# 1. single inheritance
# 2. multilevel inheritance
# 3. multiple inheritance                                                   


                                                         # a normal inheritance code single inheritance
# class person:
#     def name(self):
#         print('hellow my name is savitri')

# class student(person):
#     def course(self):
#         print("i am currently studying BCA")


                                                    #  this is example of multilevel inheritance
# class Intern(student):
#     def profession(self):
#         print("i am a web developer")

# savi = Intern()
# savi.name()
# savi.course()
# savi.profession()





#                                                 # this is an example of multiple inheritance
# class Morning:
#     def morning(self):
#         print("good morning")

# class Evening:
#     def evening(self):
#         print("good evening")

# class greet(Morning, Evening):
#     def hello(self):
#         print("hello")
# p1 = greet()
# p1.hello()
# p1.morning()
# p1.evening()



# Super() method

# class didi:
#     def __init__(self):
#         print('i am didi class constructor')

#     def Didi(self):
#         print("i am didi")

# class me(didi):
#     def __init__(self):
#         super().__init__()                                  # using super method to access parent class constructor
#         print(" i am me class constructor")
    
#     def savi(self):
#         super().Didi()                                    # using super method to access parent class method
#         print(" i am me")

# m = me()
# m.savi()





# Decorators
# classmethod - is used to show original class attribute value not updated instance attribute value

# class value:
#     A = 5
#     # def show(self):
#     #     print(f"the value of class attribute before class method is {self.A}")

#     # @classmethod
#     # def show(cls):
#     #     print(f"the value of class attribute before class method is {cls.A}")

# v = value()
# v.A = 80
# v.show()


# property decorators
# getter and setter

# class getterSetter:
#     @property
#     def name(self):
#         return self.ename
    
#     @name.setter
#     def name(self, value):
#         self.ename = value


# gs = getterSetter()
# gs.name = "savitri"
# print(gs.name)

# split("")  this method split the given string by the value or operator or symbol and create each items list


# operator overloading




# practice set

# q1.

