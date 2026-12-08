#isinstance() is a useful built-in function that checks wheather an object is an instance of a class or it's subclass e.g:-
class Animal:
    pass

class Dog(Animal):
    pass 

dog = Dog()
print(isinstance(dog,Dog))
print(isinstance(dog,Animal))
#boths are true cause dog is directly an instance of Dog, and Dog inherits from Animal means dog is Dog and inside Dog,Animal is inherits so dog is also Animal.
