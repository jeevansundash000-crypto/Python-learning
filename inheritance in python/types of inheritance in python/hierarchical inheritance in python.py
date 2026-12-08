#hierarchical inheritance in python means one parent class-----> multiple child classes e.g:-
class Father:
    def skill_1(self):
        print("Dog is barking")
    
class Son_1(Father):
    def skill_2(self):
        print("First son")

class Son_2(Father):
    def skill_3(self):
        print("second son")
        
class Son_3(Father):
    def skill_4(self):
        print("third son")

st = Son_1()
st.skill_1()

st1 = Son_2()
st1.skill_1()

st2 = Son_3()
st2.skill_1()


