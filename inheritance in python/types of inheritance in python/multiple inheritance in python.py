#multiple inheritance means one child------->two or more parent classes e.g:-
class Father:
    def skill_1(self):
        print("I am the father")

class Mother:
    def skill_2(self):
        print("I am the mother")

class Son(Father,Mother):#this way also we can do with multiple classes
    pass

st = Son()
st.skill_1()
st.skill_2()