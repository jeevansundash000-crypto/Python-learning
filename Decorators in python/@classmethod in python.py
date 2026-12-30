#It's works with the class itself rather than an individual object's data it's uses 'cls' as it's first parameter and requires the @classmethod decortor e.g:-
class Student:
    school ="SSDA"
    
    @classmethod
    def change_school(cls,new_school):#cls refers to class itself.
        cls.school = new_school#it accesses the class attributes/properties 
        
Student.change_school("XYZ school")
print(Student.school)

