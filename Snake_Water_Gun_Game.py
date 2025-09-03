import random

computer = random.choices[-1,0,1]
youChoice = int(input("Enter snake 's' Water 'w' or Gun 'g' "))
dict = {"s" : 1, "w" : 0, "g": -1}

you = dict[youChoice]

