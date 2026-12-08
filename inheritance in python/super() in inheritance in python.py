#super() in inheritance in python is same just we already discussed in constructor in python.
#super() in inheritance is a constructor that allows a child class to use parent method even boths have their own method e.g:-
class Person:
    def __init__(self,name):
        self.name = name
    
class Men(Person):
    def __init__(self,name,age):
        self.age = age
        super().__init__(name)
        
hp = Men("jeevan",18)
print(hp.name)
print(hp.age)