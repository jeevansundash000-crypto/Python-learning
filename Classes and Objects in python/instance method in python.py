#It's method that works with the data of an individual objects and simply instance== objects e.g:-
class Student:
    def __init__(self,name,age):
        self.name = name 
        self.age = age
    def details(self):#we use self to work data for particular objects. 
        print("Name:",self.name)
        print("Age:",self.age)

st = Student("jeevan",18)
st1 = Student("Aashish",17)
st.details()
st1.details()
