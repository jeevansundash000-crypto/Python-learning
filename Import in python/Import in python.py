##Python is like a huge toolbox. python already has many useful tools, but they are organized into different modules. Import means "python, bring this module into my program so I can use it's tools."
import math  # here math is a  module containing many mathematical tools.

a = math.sqrt(
    25
)  # here math is the module, sqrt is a tool/function inside that module and 25 the number we give it.
print(a)
##we can also import something directly e.g:-
from math import sqrt

print(sqrt(25))  # we import directly.
##we use import to make our work easy and simple e.g we can to calculate the square root of any number instead of making it's our-self we use math as a module/tool box to make our work easy and simple.
##random is a module that contains many tools to generate random numbers. we can use it to generate random numbers in our program.
import random

number = random.randint(
    1, 11
)  # here in randint rand means choose unpredictable number and int means integer whole number.
print(number)
##Some more about random module and it's function:-
import random

names = ["jeevan", "Aashish", "Manoj"]
print(
    random.choice(names)
)  # here choice is a function that choose random item from the list.
from random import shuffle

numbers = [1, 2, 3, 4, 5]
# print(shuffle(numbers))#here shuffle is a function that randomly mix any list or data.we can't directly print it because it's doesn't return any value but we can call or print it after shuffling.
shuffle(numbers)
# print(numbers)  # here we print it after shuffling.
from math import sqrt, pi  # here pi means 22/7 as we already used in maths

result = sqrt(9) * pi  # here first sqrt of 9 is 3 then 3*22/7 will be.
# print(result)#result will be something 9.42.......
# from math import * #it's means we are calling all the math function which cause confused so it's not recommended so we should call the function when we need it.
# as function is useful and a shortform of any modules,fuction and variables e.g:-
# from math import sqrt as s#this also right
# from math import pi, sqrt as s #here sqrt and pi is written in short form
import math as m  # we can give math any name or alphabet but not number

result = (
    m.sqrt(9) * pi
)  # we can do *m.pi also#here we should need to write whole math simply m
# print(result)
# dir is built in function in python that let you to see all the function,variables inside any module
import math

# print(dir(math))#we can see all things inside the module math
# print(math.pi, type(math.pi))#using this we can see the function,variable type
# def welcome():
#     print("Welcome all of you")

# jeevan = "A good boy"

# from jeevan import welcome,jeevan

# welcome()
# print(jeevan)#basically this wouldn't work in order to work we have to first make a new file jeevan.py
