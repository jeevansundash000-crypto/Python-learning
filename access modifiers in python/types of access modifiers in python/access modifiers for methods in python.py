#As we can use access modifiers in python class attributes but we can also use it inside class methods e.g: def ????(self) e.g:-
class Method:
    def public_method(self):
        print("Public")
    def _protected_method(self):#_protected this first underscore is a protec...... type.
        print("protected")
    def __private_method(self):#__(double (__)) means mangling and private type.
        print("private")
    
st = Method()
st.public_method()
st._protected_method()

#Name mangling 
st._Method__private_method()