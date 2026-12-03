#delattr() is used to delete an attributes from an object e.g:-
#syntex = delattr(object,attribute_name)

class Student():
    def __init__(self):
        self.name = "jeevan"
        self.age = 18
        
st =Student()
delattr(st,"age")#deleted age.
print(st.name)
print(st.age)#this will gives an error due to we deleted it.
#del st.age #we can do like this also.