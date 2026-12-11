#It's indended for internal use within the class only e.g:-self.__name (double underscore(__)).
class Student:
    def __init__(self,name,age):
        self.name =name 
        self.__age =age
    def show(self):
        print(self.name)
        print(self.__age)
    
    
st = Student("Jeevan",18)
st.show()
#it's works cause show method is inside that class where we use __double underscore.

#But if used this e.g:-
class Men:
    def __init__(self):
        self.name = 'jeevan'
        self.__age = 18
    def display(self):
        print(self.name)
        print(self.__age)
    
pt = Men()
pt.display()
# print(pt.__age)#this gives AttritutesError cause self.__age is within that class and only access from inside that class not from outside and python applies Name Mangling in to double-underscore attributes which makes and change it's name to make difficult to access but we can access it by e.g:-
print(pt._Men__age)        
#So,private attruibutes aren't completely inaccesssibl just name mangling make it difficult to access by chaging it's name but value is same as we put and in python private is not completely inaccessible it's mainly a mechanism to avoid accidental access and overriding.

