##The @ decorator syntax means a short and simple form of writing decorator e.g:- instead of writing:
def decorator(func):
    def hello():
        print("hello,welcome")
    return hello
def bye():
    print("Bye")
hello = decorator(bye)# it's so long so we use @decorator for easy ways
hello()
#here we write hello = decorator(hello) but using @decorator it's more easy e.g 
def decorator(func):
    def hello():
        print("hello")
        func()
        print("bye")
    return hello
@decorator#here instead of writing hello = decorator(hello) like in line 4 we can write this and python automatically performs item = decorator(hello)
def hello():
    print("hello,welcome")
hello()
#it's firstly difficult to understand but later easy.
#others example is in file decorator with arguments in python.py

##This is an important concepts:-           
def my_decorator(func):
    def wrapper():
        print("hello world!")
        func()
        print("Bye world")
    return wrapper()#as you see that normally we use returun wrapper but here we use () it's automatically executed the function we don't need to call it like this my()at the end line 
@my_decorator#it's my_decorator = my_docorator(my)
def my():
    print("Nice to meet you")


##Decortor with their own arguments means noramlly decorator takes another function but we can also gives it'self an arguments 
#normally if we want to repeat a function 3 time we do like this:
def repeat(func):
    def hi():
        for i in range(3):
            func()
    return hi
def ad():
    print("hello world!")
ad = repeat(ad)
ad()
#In this way we can multiple print but if we want to repeat a funcion 5 times we should have to modify decorator so instead we want to pass the number of repeatitions as an argument.





def repeat(times):#it's receive the numbers of repetitions e.g:- 3 

    def decorator(func):#it's receives the original function(say_hello)

        def wrapper():#it's executed the original function repeatedly
            for i in range(times):#range(3) means 0,1,2 where 0 = print(hello) again 1 =same again 2 = same
                func()

        return wrapper

    return decorator


@repeat(3)#say_hello =repeat(3)(say_hello) this one expression @ involves 2 function calls e.g:- repeat and say_hello. repeat(3) calls the outer function and gets decorator,(say_hello) passes the original function(say_hello) into decorator.
#@repeat(3) is firstly conused but later easy just say_hello =repeat(3)(say_hello) and we executed repeat(3) by say_hello() after it return decorator and inplace of repeat(3) in say_hello = repeat(3)(say_hello) decorator came and it's became say_hello = decroator(say_hello) and others step we already know.

def say_hello():
    print("Hello!")


say_hello() 

##Multiple decorator on one function it's so easy e.g:-
def first(func):
    def bye():
        print("first")
        func()#result will be first, i will....,second and i will....
    return bye

def second(func):
    def goodbye():
        func()#but this don't executed because just above it we do func()
        print("second")
        func()
    return goodbye

@first#like this goodnight = first(second(goodnight)) boths used same function.
@second
def goodnight():
    print("I will go on boths decoartor")

goodnight()


        
        
    
        