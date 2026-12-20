#In python, a class has two important types of variables they are boths used to store data, but the main differences is where the data belongs and wheather it is shared betn objects e.g:- Instance and class variables.
##we can check instance and class variable e.g:-
#1)__dict__ attributes let's us see an objects instance attributes or a class attributes e.g:-
class Student:
    school = "XYZ school"
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
st = Student("jeevan",18)
print(st.__dict__)
print(Student.__dict__)
#school is missing cause school isn't stored as an instance variables it's stored in the class.The class __dict__ contains it's class attributes,including schoool(along with others python-generated attributes).

#vars() can also show an object's instance attributes e.g:-
print(vars(st))
#for an ordinary objects,vars is better than __dict__.
 
#we can use class varibles inside instance methods e.g:-
class Hero:
    school = "ABC school"
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def details(self):
        print(self.name)
        print(Student.school)#we accessed the class variable through the class name e.g Student we can also write like this:
        print(self.school)#boths are same but Student.school makes it clear that we want the class varibles.
s = Hero("jeevan",18)
print(s.name)
s.details()

#We can change class variables by instance methods but becareful how we change them e.g:-
class Zero:
    play = "Play ground"
    def change_play(self):
        Zero.play = "New play ground"#this change the acutal class variable but i we written self.play = "New play ground" it would create an instanc variables instead.
        
a = Zero()
b = Zero()
a.change_play()
print(a.play)
print(b.play)

#this one is important e.g:-
class Hi:
    subject  = []
sl = Hi()
si = Hi()
sl.subject.append("python")
print(sl.subject)
print(si.subject)#si also can access python cause boths objects are accessing the same class-level list for lists and dict,be especially careful with class variables if every student(objects)needs separates list, creates it inside __init__ e.g:-
#def __init__(self):
#   self.subject = [] like that.

