# Function is used to separate code
#input also gives you a strings so we should use int to print any numbers
# def calculateGmean(a,b):
#     mean = (a*b)/(a+b)
#     print(mean)
# b = 5
# if b>a:
#     print("second number is greater")
# else:
#     print("first number is greater")    
# calculateGmean(a,b)
# c = 7
# d = 9
# if c<d:
#     print("secong number is greater")
# else:
#     print("first number is greater")    
# calculateGmean(c,d)
# def name():     
    # pass
# # function arguments in python 
# def average(a,b):
    # print("The average is ", ( a+ b )/2)
# average(1, 3)
# 1.no default arguments
def name(person = "jeevan"):
    print("hello", person)
name()
# 2.no multiple arguments
def add(a,b):
    print(a + b)
add(5,9)
# 3.no positional agruments
def student(name, age):
    print("name:", name)
    print("age:", age)
student("kenish", 18)
# 4.no keyboard arguments
def favorite(places,games):
    print("places:",places)
    print("games:", games)
favorite(places= "belbari", games= "mlbb")
# *args
def add(*numbers):
    total = 0
    for numbers in numbers:
        total += numbers
    print(total)
    
add(10,20,30,40)
# **kwargs
def student(**details):
    print(details)
student(name = "aashish", Grade = 11, address = "Nepal " )
# Finished 

    


 