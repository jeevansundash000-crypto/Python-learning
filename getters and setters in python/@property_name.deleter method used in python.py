#Another useful property it's allows us to control what happens when someone deletes a property using del e.g:-
class Student:
    def __init__(self,age):
        self.__age = age
        
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, new_age):
        if new_age>= 0:
            self.__age =new_age
        else:
            print('Invalid age!')
            
    @age.deleter#creates the deleter
    def age(self):
        print("Age deleted")
        del self.__age
        
student1 =Student(16)
print(student1.age)
del student1.age#after def self.__age deleted then this del student1.age will raise an AttributeError cause the __age(attributes) is no longer exists.
