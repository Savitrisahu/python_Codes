# age = int(input("Enter your age : "))
# if(age >= 18):
#     print("you can play")

# elif (age > 20):
#     print("hajha")

# else:
#     print("get lost ")



# Practice Questions 

# Q1.
# num1 = int(input("Enter a number "))
# num2 = int(input("Enter a number "))
# num3 = int(input("Enter a number "))
# num4 = int(input("Enter a number "))

# if(num1 > num2 and num1> num3 and num1>num4):
#     print(num1, " is the largest number")

# elif(num2 > num1 and num2> num3 and num2>num4):
#     print(num2, " is the largest number")

# elif(num3 > num1 and num3> num2 and num3>num4):
#     print(num3, " is the largest number")
# else:
#         print(num4, " is the largest number")


# # Q2. 
# m1 = int(input("Enter marks for subjects"))
# m2 = int(input("Enter marks for subjects"))
# m3 = int(input("Enter marks for subjects"))
# percentage = (100*(m1+m2+m3))/300
# if(percentage >= 40 and m1>=33 and m2>=33 and m3>=33):
#     print("you got passed")
# else:
#     print("you failed")


# Q3. 

# p1 = "make a lot of money"
# p2 = "buy now"
# p3 = "subscribe this"
# p4 = "click this"

# message = input("Enter a message")

# if((p1 in message)or (p2 in message) or (p3 in message) or (p4 in message)):
#     print("The message you received is a spam message")
# else:
#     print("The message you received is not a spam message")

# Q4.

# strings = input("enter a name")
# if(len(strings)<10):
#     print("the string contains less than 10 letters")
# else:
#     print("everything is fine")

# Q5.

l = ["savitri", "sarita", "radha", "gunjan"]
name = input("Enter your name : ")

if(name in l):
    print(l[name])

else:
    print("name does not found in this list")