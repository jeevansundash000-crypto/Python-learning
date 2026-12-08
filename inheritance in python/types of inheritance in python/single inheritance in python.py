#single inheritance in python means one parent------>one child e.g:-
class Parent:
    def display(self):
        print("I am parent")

class Child(Parent):
    def display2(self):
        print("I am child")

st = Child()
st.display()