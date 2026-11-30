#Continue from some basic in decorator in py.py
#This is an important concepts what happens if our original function accept arguments let's see an e.g:-
# def add(a,b):
    # print(a+b)
# add(10,20)
#if we use this in our previous decorator, it will cause an error e.g:-
# def decorator(func):
#     def wrapper():
#         print("hello")
#         func()
#         print("bye")
#     return wrapper

# @decorator #hi = decorator(add)
# def add(a,b):
    # print(a+b)
# add(10,20)#this cause an error our wrapper doesn't accept any arguments as we can see e.g def wrapper(no arguments) like add has (argu1,argu2) so we can solve this using *args and **kwargs 
##*args means collects positional arguments into a tuple.
##**kwargs means collects keyword arguments into a dictionary e.g:-
def decorator(func):
    def wrappper(*args,**kwargs):
        print("hello")
        func(*args,**kwargs)
        print("bye")
    return wrappper

@decorator
def add(a,b):
    print(a+b)
add(10,20) #or we can also use keyword arguments e.g:-
add(a=10,b=20)
#We use this cause we don't always know how many arguments the original function will receive they make our decorator flexible.

##Returning values from decorated functions this is one of the most common mistakes beginnners make e.g:-
def multiply(c,d):
    return c*d
result = multiply(2,2)
print(result)
#Now let's decorate it
def decorator(func):
    def wrapper(*args,**kwargs):
        print("hello")
        func(*args,**kwargs)
        print("bye")
    return wrapper

@decorator #hi = decorator(multiply)
def multiply(a,b ):
    return a*b
aa = multiply(2,2)
print(aa)#this gives None cause in this line func(*args,**kwargs) it executes the function but doesn't save or return it's result so correct way is:-
def decorator(func):
    def wrapper(*args,**kwargs):
        print("hello")
        result = func(*args,**kwargs)#this line first callls the original function(multiply) and stores it's returned value(return e*f)
        print("bye")
        return result #this line return that value to whoever called the decorated function
    return wrapper

@decorator #hi = decorator(multiply)
def multiply(e,f):
    return e*f
result = multiply(2,3)
print(result)
#Remember if your original function(multiply) return something,your wrappper should generally return it too.
 
