#Imagine we have a class named Student e.g:-
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
student1 = Student("jeevan",18)

print(student1.name)
print(student1.age)
#from here it's good but what happpens if we enter negative age e.g: -18 python accepts it! there is where getters and setters become useful e.g:-
class Age:
    def __init__(self,name,age):
        self.name = name
        self.__age = age# age is here 16 we put and this __age called name mangling in python it change internal attributes name(age) to make more difficult to access, it doesn't make the attributes completely private,but it discourages direct access.
        
    #getter
    def get_age(self):#this method retrives or get or take the age.
        return self.__age#it's change the store value
    
    #setter
    def set_age(self,new_age):#new_age receives the new value(18)
        if new_age >=0:#it's check wheather the age is valid
            self.__age = new_age# self.__age now takes or updates the attributes(age)
        else:
            print("Age cannot be negative!")
            
student1 = Age("jeevan",16)
print(student1.get_age())#it's calls the getter and return the value of __age.
student1.set_age(18)#if we write student1.set_age(-18) then age cannot be negative will be executed.
print(student1.get_age())
#Normally if we write self.anything  = properties e.g age then this anything store or works like a variable but if we write self.__anything this double ___(underscore) activates something called name mangling in python and python internally changes it's name to something like __(class name__variable name) e.g __Age__age.
#Important: Getters receive or get values,while setters control how values are changed.