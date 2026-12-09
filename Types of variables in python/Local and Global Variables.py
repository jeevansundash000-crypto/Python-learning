# Variables in python is divided into local and global
# Global variables means all varibles outside of any function, we can accessed them inside and outside function and last until the program ends e.g print(),len() or usually have parentheses() attached to them.
# Local variabels means variables inside a specific function only inside that specific function and created when the function runs and deleted when the functions ends e.g def
a = 10
print(a)  # global because we can use it outside


def hello():
    print("I am local varibles inside def functions")
    a = 8
    print(
        a
    )  # this is inside def functions or local function so it's will gives 8 although there is already a available.


# print(a)# this is outside the def local functions so it wil gives result 10.
# hello()
# def hi():
#     name= "jeevan"
#     print(name)

# hi()
# print(name)#it will gives an name error because name is not defined and inside local name is define but that is local varibles that can't be access globally like this way
##global keyword is a key that tells python that we want to change a global variable from inside a function or local varibles.
b = 10


def oi():
    global b  # it's allow the function to change the global varible from 10 to 20
    b = 20
    print(b)


oi()
print(
    b
)  # now new b is 20 in this process we use global keys to change same global variables name to same another functions variables name but with changing it' value.
