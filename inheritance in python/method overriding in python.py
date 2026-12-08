#method overriding means a child class and a parent class has a same method name and when we call/run then child version method is used even boths child and parent has the same method name e.g:-
class Animal:
    def sound(self):
        print("Animal is laughing")

class Bird(Animal):
    def sound(self):
        print("Bird is flying")

st = Bird()
st.sound()
#this bird(child method is executed even boths parent and child has same method name so if we want to executed boths child and parent output then we can use super() e.g:-

class Animals:
    def sound(self):
        print("Animal is laughing.")
    
class Birds(Animals):
    def sound(self):
        print("Bird is flying.")
        super().sound()#this allows child class to access parent method.
        
st1 = Birds()
st1.sound()