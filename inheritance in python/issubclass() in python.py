#It's built-in function in python that checks wheather one class inherits from another e.g:-
class Hero:
    pass 

class Zero(Hero):
    pass
 
print(issubclass(Zero,Hero))#true
print(issubclass(Hero,Zero))#false
#first true cause issubclass(Zero,Hero) here Zero is subclass and Hero is parent class so Zero is subclass of Hero and False cause Hero isn't subclass of Zero. Parent class == head class and child class == subclass.

