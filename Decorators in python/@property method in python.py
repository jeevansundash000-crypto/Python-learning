##@property is a functools module method that let's us allow a method to be accessed like an attributes e.g:-

class Student:
    def __init__(self,name):
        self.name =name
    
    @property
    def student_name(self):
        return self.name
    
student =Student("jeevan")
print(student.student_name)#notice we don't used () like this student.student_name() like we normally do in class to access it's method means attributes means class properties e.g: class Student properites is name and if we want to see class Student name then we normally do student.student_name to see name 