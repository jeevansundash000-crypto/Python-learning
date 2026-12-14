#factorial(5)=5*4*3*2*1
#factorial(4)=4*3*2*1
#factorial(0)=1#this should be known and it's written using ! e.g 0!=1
#factorial(n)=n*factorial(n-1)
#we can write like this also 5!=5*4! , 4!=4*3! and likewise....
#this also n! = n*
# def hello():
    # print("hello world")
# hello()
# def life():
    # print("life is sturggle")
# life()

# def add():
    # return 1
# n = add()
# print(n)
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)#we put one function factorial inside the same functions but with different code here another functions is with (n-1)
print(factorial(1))
print(factorial(4))
print(factorial(9))
print(factorial(0))
#fibonacci sequence it's a numbers which each numbers = previous sum of two fibonacci numbers
f0 = 0
f1 =1 # this two are the first two numbers of fibonacci suquence
f2 = f1+f0
f3 = f2+f1# and so on
#formula fn=f(n-1)+f(n-2)
