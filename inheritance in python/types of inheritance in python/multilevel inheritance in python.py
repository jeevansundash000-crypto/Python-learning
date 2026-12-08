#multilevel inheritance in python means one grand_parent---->parent---->child e.g:-
class Grandparent:
    def skill_1(self):
        print("I am inside parent now")

class Parent(Grandparent):
    def skill_2(self):
        print("I and grandparent is inside child now")
        
class Child(Parent):#child can use grandparent and parent boths method.
    pass

st = Child()
st.skill_1()
st.skill_2()
