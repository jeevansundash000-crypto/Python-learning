#inheritance is an OOP concept that allows one class to acquire(get) the properties and methods of another class. Imagine a father and a son,father has some properties and abilities(method) and a child can inherit or have some of those father properites and abilites and a child can also have it's own additional properties and abilities python works similar with classes and this concept we already discussed in constructor inheritance but little only e.g:-

class Father:#parent class(also called Base class)
    def show(self):
        print("I am the father")
    
class Son(Father):#son is the child class(also called Derived class)
    pass#it's means we aren't adding anything inside the Son class yet.

obj = Son()#creates an object of Son
obj.show()#calls the method inherited from Father.
#Important: Even though we created an object of Son,we can use the show() method of Father that's inheritanc!
