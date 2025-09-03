
# l = ["savitri", 1,5,"radha",354,435]
# i=0
# while(i<len(l)):
#     print(l[i])
#     i+=1

# for i in range (1,10):        # range method prints the value from the given range (10) is eual to = (0,10)
#     print(i)

# i =5
# for i in range(3):            # range method only prints the value between the given num inside bracket
#     print(i)

# for i in range (0,40,4):          # this will prints the i from 0 to 40 while skipping 4 items 
#     print(i)

# l2 = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# for i in l2 :                       # this code iterate the elements of l2
#     print(i)

# t = (2,54,65,43,46,67,45)
# for i in t:                         # this will print the all elements of the touple
#     print(i)

# name = "savitri"
# for i in name:                      # this will iterate the string 
#     print(i)
# else:                               # we can use else with a for loop 
#     print("done")

# for i in range(1,51):
#     if(i == 5):
#         continue                        # continue skip that particular iteration
#     if(i == 11):
#         break                           # break means exit the loop 
#     print(i)

# for i in range (20):
#     pass                                # pass statement let the postpond of the work of a code to execute another code first
    # like - here you write half for loop code, but now you want to write first while loop code so if you don't wite pass this will give error, but pass not give errors

# l = 0
# while(l<10):
#     print(l)
#     l+=1




# Practice set

# # Q1.
# num = int(input("Enter a number to print it's multiplication table : "))

# for i in range(1,11):
#     print(f"{num} * {i} = {num*i}")

# # Q2.
# l = ["Harry", "Sohan", "Sachin", "Rahul"]

# for name in l:
#     if(name.startswith("S")):
#         print(f"hello {name}")

# Q3.
# i = 1
# while(i<11):
#     print(f"{num} * {i} = {num*i}")
#     i+=1

# Q4.

# for i in range(2,num):
#     if(num% i == 0):
#         print(f"{num} is not a prime number")
#         break

#     else:
#         print(f"{num} is a prime number")

# Q5.

# num2 = int(input("Enter a number to print it's multiplication table : "))
# i = 1
# sum = 0
# while(i<=num2):
#     sum += i
#     i+=1
#     print(sum)

# # Q6.
# num3 = int(input("Enter a number to print it's multiplication table : "))
# factorials = 1
# for i in range ( 1, num3+1):
#     factorials = factorials * i
#     print(f"fatorial of {num3} is {factorials}")

# Q7.
# n4 = int(input("Enter a number to print it's multiplication table : "))

# Q8.
for i in range(1,4):
    print("*")

# # Q 10.
# n5 = int(input("Enter a number to print it's multiplication table : "))

# for i in range(1,11):
#     print(f"{n5} * {11-i} = {n5*(11-i)}")                                           # for printing a reverse order multiplication table

