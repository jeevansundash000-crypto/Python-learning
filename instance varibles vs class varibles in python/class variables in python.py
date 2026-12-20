#It's varibles that belong inside the class itself rather than to an individual objects in simple it's shared among objects of the same unless an objects of that class created it's own instance variables attributes(properties(e.g: self.name(name is properties))) with the same name. we generally created it inside the class methods but inside the class e.g:-
class Student:
    school = "ABC school"#class variables.
    
    def __init__(self,name,age):
        self.name =name
        self.age = age
    
st1 = Student("jeevan",18)
st2 = Student("Aashish",18)
print(st1.school)
print(st2.school)
print(Student.school)
#we created class varibles once but it's can be used all obj that belong to class Student and it's store in class level so it can be used among all same class obj but when accessing them we should access though it name e.g school this store the class varibles information.
#we can modify them using same class name e.g:-
class Hero:
    sh ="ABC school"
    
st = Hero()
st1 = Hero()
Hero.sh = "New school name"#we modified the class variables 
print(st.sh)
print(st1.sh)

##Very important what happpens when we modify a class varible through an object this is the confusing part of this topic e.g:-
class Zero:
    zero = "Before modifiying"
    
z  = Zero()
b  = Zero()
z.zero = "New class variable"
print(z.zero)
print(b.zero)
print(Zero.zero)
#Only z can access New variables because when we write z.zero = "New class variable" then python creates a new instance varibles named zero inside z it doesn't modify the original class variables only a new varibles being created inside z and python looks for the objects own attributes if it finds obj own attributes then it uses that value otherwise, it looks for the attribute in the class that's much.
#to change the actual class variable use class name and . class variable name e.g: Student.school = 'Zyz school".

