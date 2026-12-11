#It's accessible from inside and outside the class e.g self.name e.g:-
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def details(self):
        print(self.name,self.age)#attributes is also access from inside.
        
st = Student("jeevan",18)
print(st.age)#attributes is also accessible from outside.
print(st.name)

st.details()#methods is also accessible from outside.