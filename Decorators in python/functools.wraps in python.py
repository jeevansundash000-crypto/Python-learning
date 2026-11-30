##continue from @decorator in python.py

##Decorators with class methods and function 
#Decorator is not only used for oridinary functions python also provides built-in decorator some important ones are:-

#@staticmethod-defines a method that does't automatically receive self. @classmethod-defines a method that receives the class as cls. @property -allows a methods to be accessed like an attribute and @functools.wraps we can see this all methods in their own file.

##functools.wraps is an bulit-in modules of decorator that preserves important infomation about the original function.


from functools import wraps

def my_decorator(func):
    @wraps(func)#@wraps tools of functools module
    def wrapper(*args,**kwargs):
        return func(*args,**kwargs)
    
    return wrapper

@my_decorator 
def hello():
    ' ' ' This function says hello.' ' ' #this is doc-string that always be written at the first line inside any function.
    print("hello")
    
print(hello.__name__)
print(hello.__doc__)

#or another e.g:-
def my_decorator(func):
    def wrapper():
        print("hello")
        func()
    return wrapper

@my_decorator
def say_hello():
    " " " This is my original function." " "#this is a doc-string we can access it's value or see it's value 
    print("python")

print(say_hello.__name__)#result will be wrapper but our original funcion was named say_hello,refers to the wrapper function therefore python sees the wrapper's name so inorder to solve this problem we use functools.wraps e.g:-
def my_decorator(func):
    
    @wraps(func)#if we remove it than it output gives none cause after it's my_decorator return wrapper then say_hello refers to wrapper not directly to the original function so say_hello.__name__ gives wrapper and __doc__ gives None. it's gives none cause we never wrote a doc-string inside wrapper the original function doc-string belong to the original function,not automatically to the new wrapper function. @wraps(func) tells python to preserve important information from the original function when creating the wrapper e.g: it's preserves __name__ == wrapper to say_hello and __doc__ == None to this is my original function(doc-string content).This inforamtion called function metadata,meta data means information that described something
    def wrapper(*args,**kwargs):
        print("hello")
        
        return func(*args,**kwargs)#it's executed the original function and return it's actual result.
    return wrapper

@my_decorator
def say_hello():
    " " " This is my original function." " "
    print("hello")

print(say_hello.__name__)#__name__ gives the function name or store function name e.g:- say_hello.
print(say_hello.__doc__)#used to see the doc-string ,doc-string is inside function say_hello() so say_hello.__doc__ becomed.
#In python every function has some built-in attrtibutes(properities) that store inforamation about that function two important ones are:- 1)__name__ that stores the function's name and __doc__ that stores the function's doc-string.
hi = say_hello.__name__
print(hi)
hel = say_hello.__doc__
print(hel)#this two also we can write.

#@wraps(func) is a built-in wraps decorator that preserves metadata from func(the original function).


