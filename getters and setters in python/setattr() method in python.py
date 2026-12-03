#setattr() is used to create a new attribute or change the value of an existing attribute e.g:-
#syntex: setattr(object,attribute_name,value)

class Student:
    def __init__(self):
        self.name = "jeevan"
        self.age = 16

st = Student()
setattr(st,"age",18)#first age is 16 but here we change it's value (st,"age",18) 
print(st.age)

#we can create new attributes using it's e.g:-
class Hero:
    def __init__(self):
        self.caste = "sundash"

s1 = Hero()
setattr(s1,"grade",11)
print(s1.grade)#we never created grade but setattr() created it dynamically for the  particular object.

