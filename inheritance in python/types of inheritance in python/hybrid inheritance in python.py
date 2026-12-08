#hybrid inheritance is the combination of multiple inheritance(all the types of inheritane in python)in python e.g:-

class A:
    def hello_1(self):
        print("I go to inside B")

class B(A):
    def hello_2(self):
        print("I and A go inside D")
        
class C(A):
    def hello_3(self):
        print("I and A go inside D")
        
class D(B,C):
    def hello_4(self):
        print("We A,B and C are inside D")
        
hi = D()
hi.hello_1()
hi.hello_2()
hi.hello_3()
hi.hello_4()

