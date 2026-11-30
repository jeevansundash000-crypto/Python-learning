#Python allow us to decorate classes a class decorator receives a class and return a class(or another suitable replacement) e.g:-
def my_decorator(cls):
    print("Class is being created!")
    return cls
@my_decorator #Student = my_decorator(Student)
class Student:
    def show(self):
        print("Hello student!")
        
st = Student()
st.show()
#class decorator is useful for registering classes,adding attributes, or modifying class behaviour.
