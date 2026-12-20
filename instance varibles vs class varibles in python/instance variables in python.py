#It's variables that belongs to a particular object(instance) of a class in simple we create a class and we make different objects that objects is instance but we create instance variables using 'self' inside the constructor(__init__) e.g:-
class Student:
    def __init__(self,name,age):
        self.name = name 
        self.age = age
    
inst1 = Student("jeevan",18)#instance 1
inst2 = Student("Aashish",18)#instance 2

print(inst1.name,inst1.age)
print(inst2.name,inst2.age)
#each objects has it's own value and it's store in inside class __init__ and with the help of __init__ and self class takes each objects values as a separate value.
