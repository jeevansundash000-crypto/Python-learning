#A decorator is a functions that takes another function as an argument, adds some extra functionality to it, and returns a function e.g:-
#suppose we have a function:
def hello():
    print("hello")
    
hello()
#now imagine we want to print something before and after calling hello() means we want to print() something before we use execute hello() and print something after hello() is executed or we want to do three things when calling the fuctions then we simply modify our original functions e.g:-
def hello():
    print("starting")
    print("hello")
    print("finished")
hello() 
#or like this 
# print("starting the funcitons")
# hello()
# print("funcions finished")
#Three important concepts in decorators:-
##1)functions are objects means we can assign a function to a variable e.g:-
def greet():
    print("hello")
new = greet#this works cause we assign the function greet to new 
new()
# new = greet #means assigns(store) the functions itself
# new = greet() #calls the function(greet()) and assigns it's return value(store it value in new).

##2)functions can be passed as arguments means python allows us to pass one function into another function e.g:-
def greet():
    print("Namasta")
def welcome(func):#here first func(welcome) passes me then welcome(greet) means in place of func,greet function and it's value comes(func ==greet) here  then as we already know that func is in welcome also means call me self then func() means call the function(greet) and passes it's result means print("namasta") or func receives the greet function.
    func()#calls the original function(greet)
welcome(greet)#here greet is passed as an argument
#func is used to passes the function itself
#func() used to call the function and passes it's result.

##3)Returning a function means a function can also return another function e.g:-
def outer():
    def inner():
        print("hello from inner")
    return inner
result = outer()#outer() runs
result()#result() exeutes inner().
#These three are the foundation of decorators.

#So, let's create our first simple decorators step by step:-
def decorator(func):#create a function decorator and func == hello as we see then if we call decorator then hello() executes it's accept another function(hello) as argument.
    def wrapper():#inside decorator we create another function which add extra functionality.
        print("I will executed first ")#this first executed before func()(orginal function) executed.
        func()#this calls the original function(hello) that we passed as argument into the decorator
        print("I will executed last")#this executed after original function executed
    return wrapper#we return the wrapper function without calling it means if we call the function decorator then this wrapper() and it's inside content automatically return or exectued.
def hello():
    print("Hello, welcome")
new_function = decorator(hello)
new_function()
#return wrapper #returns the function 
#return wrapper() # calls the function and return it's result and this two are important concept.


##The @ decorator syntax means a short and simple form of writing decorator e.g:- instead of writing:
def hello():
    print("hello,welcome")
hello = decorator(hello)#this code is complete in line 46 to 54 this code just for understanding the @decorator syntax concept 
#here we write hello = decorator(hello) but using @decorator it's more easy e.g 
def decorator(func):
    def hello():
        print("hello")
        func()
        print("bye")
    return hello
@decorator#here instead of writing we can write this and python automatically performs item = decorator(hello)
def hello():
    print("hello,welcome")
hello()