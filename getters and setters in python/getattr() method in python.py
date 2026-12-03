#This is python built-in function.
#getattr() means Gets an attributes dynamically that allows us to get(read) the value of an object's attributes using its name as a string e.g:-
class Student:
    def __init__(self):
        self.name = "jeevan"
        
st = Student()
print(getattr(st, "name"))#this gives jeevan as output but normally we access attributes like this print(st.name) but using getattr we can access attributes value using that value varible or storing name as a string e.g self.name(name is varible ) = "jeevan"(value that is store inside name) so we can access it using it's variable name as string e.g: "name".
#this is the syntex of it's getattr(object_name, it's attributes name using string "")
#if the attributes doesn't exist then it's will gives AttributeError so we can provide a third argument as a default value  e.g: print(getattr(object_name,"attibute_name","Not found")) if the atttribute_name doesn't exist then this third argument will executed inorder to prevents Error.
