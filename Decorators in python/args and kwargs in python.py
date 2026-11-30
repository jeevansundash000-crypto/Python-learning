#Understanding about *args and **kwargs more detaily e.g:-
def student(*args,**kwargs):
    print(args)#it's accepts positional arguments e.g:- jeevan,18 while
    print(kwargs) #it's accept keyword arguments e.g:- city&country are keyword while belbari&nepal are it's value we already use this in dictionary.
student("jeevan",18,city = "Belbari",country = "Nepal")#here student is the original function and whose value are passed to it's def student 
student("Aashish",17, "Limbu",city = "Belbari",country = "Nepal")#this also same and we can also use this type and our original function doesn't have know how many arguments our original function might receive so we use *args and **kwargs for easy and flexible
#this is so easy to use and understanding listen we use this in decorator cause we don't know how many arguments the original function(student) might receive and student wouldn't be jeevan only others also be so we can use one function for many student and their extra details also 