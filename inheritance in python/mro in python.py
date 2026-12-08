#MRO refers to method resolution order which is important in multiple inheritance in python.
#imagine two parent classes having same method with same name e.g:-
class Father:
    def show(self):
        print("Father method")
    
class Mother:
    def show(self):
        print("Mother method")
        
class Child(Father,Mother):
    pass

st = Child()
st.show()
#method method doesn't executed cause python follows something called mro, it determines the order in which python searches for methods and attributes we can see the order using
print(Child.mro())
#print(Child.__mro__) this also same
#python searches like this child--->father--->mother--->object it's finds show() in father so it executes that method.
#It's simple just Child(Father,Mother) this order here father came first so python checks for show() and if we write Child(Mother,Father) mother first then python first searches in mother about show().