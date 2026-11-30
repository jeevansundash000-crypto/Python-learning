#Python already provides some useful decorators we don't always need to create own e.g:-
#@staticmethod - usually belong to a class's namespace but doesn't automatically receive self or cls e.g:-
class Calculator:
    @staticmethod
    def add(a,b):
        return a + b
print(Calculator.add(10,20))
#we don't need to create an object a static method is useful when a function is logically related to a class but doesn't need to access it's instance or class data.

#@classmethod - it's receives the class itself as it's first argument,conventionally named cls e.g:-
class Student:
    school = 'ABC school'
    @classmethod
    def show_school(cls):#cls refers to the class
        print(cls.school)#accesses the class varible.
Student.show_school()
#here class itself received as a arguments.