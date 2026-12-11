##Intended or use for inside the class and it's subclasses e.g self._name it's written using _(underscore) e.g:-
class Student:
    def __init__(self,name,age):
        self._name = name
        self._age = age
    def details(self):
        print(self._name,self._age)
    
st = Student("jeevan",18)
print(st._name)
print(st._age)

st.details()
#wait it print jeevan and 18 and we might be thinking if protected attributes are restricted, why can we access them outside the class? but python doesn't stricly prevent access to protected attributes. A single underscore is just a convention that tells other programmers: "Please don't access or modify this attributes direclty unless you have a good reason".

#Protected attributes with inheritance e.g:-
class Parent:#parent creates _name.
    def __init__(self):
        self._name = "jeevan"
    
class Child(Parent):#child inherits from parent. Child accesses _name through inheritance
    def show(self):
        print(self._name)
        
child1 = Child()
child1.show()
#So as we has discussed that protected level allows child to access method after inherits it and _.??? only access or use by Parent and it's subclasses.
#means if we create a parent class and a child class that inherits parent class and boths has it's own attributes then child class can access and use parent class then if we make next new class then that that class can't use parent class attributes until we make or inherits parent class into it inside and this is how it's work.
