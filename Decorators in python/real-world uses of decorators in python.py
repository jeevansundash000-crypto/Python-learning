##Decorator are useful in many real python application such as:-
#1)Timing a function e.g:-
import time#importing python built-in time module which provides function related to time.

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()#records the staring time of a function.
        result = func(*args,**kwargs)
        end = time.time()#records the ending time of a function.
        print("Time taken:",end - start)#subracting end with start time to find the exacted time that takes function takes to executed.
        
        return result
    return wrapper

@timer
def my_function():
    for i in range(1000000):
        pass#python passes it to the decorator.
    
my_function()
#It's measure the time taken by the function to execute and print it out.
# print(time.time())#it's return the current time as a number of sec since january 1,1970(unix.epoch)

#2)Authentication-style decorator- sometimes we want a function to executed only when a condition is satisfied e.g:-
def check_access(func):
    def wrapper(is_authorized):
        if is_authorized:
            print("Access granted")
            return func(is_authorized)
        else:
            print("Access denied!")
    return wrapper

@check_access
def open_page(is_authorized):
    print("Welcome to the page!")
    
open_page(True)
open_page(False)
#it's just an sample used in authentication system.

#3)Logging decorator - it's tell us which function is being executed e.g:-
from functools import wraps
def logger(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args,**kwargs)
        print(f"Finished function: {func.__nname__}")
        
        return result
    return wrapper

@logger
def add(a,b):
    return a + b

print(add(10,20))
#This pattern is useful when debugging programs means which function is being executed.


        
        