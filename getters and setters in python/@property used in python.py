#Python provides a special decorator called @property we already discussed in class and objects in python and here is also it's used it allows us to use getter and setter methods just like normal attributes e.g: use normally used student.get_age(), student1.set_age(18) like this and using @property student.age,student1.age = 18 boths normal and with @propery they and modify the same property let's see full code:
class Student:
    def __init__(self,age):
        self.__age = age
    
    #Getter    
    @property#@property converts this method into a property.
    def age(self):#so instead of calling student1.age() we can write student1.age this makes a method to access like a property.
        return self.__age
    
    #Setter
    @age.setter#this creates a setter for the property named age as we above __init__(self,age) we write here porperty named age means now we can modify property(age).
    def age(self,new_age):
        if new_age >= 0:
            self.__age = new_age
        else:
            print("Invalid age!")
            
student1 = Student(16)

#Getter
print(student1.age)#insted of student1.age() 

#Setter 
student1.age = 18#so now this automatically calls the setter we don't need to write age()

print(student1.age)
            