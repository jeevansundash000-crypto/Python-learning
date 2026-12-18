# It's built in functions that  allows us to do different works in a single list.

##map() fuction applies a functon to every item in an iterable,such as list or tuple. Basically we used it's when we want to apply same function to collection or many elements at once.
l = [1, 2, 3, 4, 5]
for i in l:
    print(i + i)# here we use for loop to double
m = [1,2,3,4,5]
def double(n):
    return n*2
result = []
for n in m:
    result.append(double(n))
print(result)#this is also used to double the numbers.
k = [1,2,3,4,5]
def double(j):
    return j * 2
result = map(double,k)#here double means function we write double not double() cause double is the function itself but double() calls the function immediately and map() needs the function itself so that it can call it for each item, while k means iterable containing the values we want to process which means "apply the double function to each item in k".
print(list(result))#put the result inside list style.
a = [3,4,5,5]
result = list(map(lambda x:x*2,a))#this list also can be directly used so we don't need to write list while print.
print(list(result))#here we can also used lambda function.

##filter() means selects items from an iterable based on a condition. We use it when we want to find even or odd numbers , finding greater or smaller numbers , finding records based on conditions and many more.
s = [1,2,3,4,5,6]#here we want to kept only even numbers so we can do like this also normal way
result = []
for e in s:
    if e%2 ==0:
        result.append(e)
print(result)

s = [1,2,3,4,5,6]
def is_even(number):
    return number % 2 ==0
result = filter(is_even,s)#is_even is the function that checks wheather a numbers is even or odd while s means to examine.
print(list(result))

s = [1,2,3,4,5,6]
result = filter(lambda n:n%2 ==0,s)
print(list(result))#we can used in lambda also.

##reduce() functions repeatedly combines items from an iterable to produce a single result. like map and filter a reduce is not a built in function that we use it directly by name we need to import it from python functools module.
add = [2,3,4,1]
total = 0

for f in add:
    total = total + f 
print(total)#here we want to combines all the items inside the add or list it's normal way

 from functools import reduce
u = [2,2,2,3]
def add(a,b):
    return a + b
result = reduce(add,u)#here add repeatly add the u varible numbers continuously and store it in result variable.
print(result)

u = [2,2,2,3]
result = reduce(lambda a,b:a + b,u)
print(result)#we can use it in lambda also.
#we can used it for multiply,sub,add,div also and if only one elements inside list then it show same that only one elements without calling the function, if empty list the it raise TypeError so we can used 0 as a initial value in the result = reduce(lambda a,b:a + b,0) like this 0 is inital value so if we call it then it show 0 for a empty list.for a normal calculation we can use sum() functions clear then reduce so we should use it when we are doing large calculations.
##for map() and filter()we should need one arguments but for reduce() we can used many arguments.






