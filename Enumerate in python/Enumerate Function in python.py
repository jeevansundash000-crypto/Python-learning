##enumerate function is a built in function in python that allows you to over a sequence  you can use it in list,tuple or string as well
# marks = [10,50,20,50,20,100]
# index = 0

# for mark in marks:
#     print(mark)
#     if index == 5:
#         print("jeevan is intelligence")
#      index +=1#This code looks long so we use enumerate function to make it shortcut and in easy way
marks = [10, 50, 20, 50, 20, 100]
for index, mark in enumerate(
    marks
):  # using enumerate like this python automatically run loops and index in one code at same time
    print(mark)
    if index == 5:
        print("jeevan is intelligence")
# enumerate function gives loops value + index value at the same time means it gives 10+it's index , 50+it's index .Doing this it's not necessary to give index+=1 it's automatically give loops+it's index positions.
fruits = ["Apple", "Banana", "Orange", "Mango"]
for index, i in enumerate(fruits):
    print(
        index, i
    )  # output is showns with it' index in we didn't put print index in this code then it's doesn't shows.
##We can change the indexing starting position.
name = ("jeevan", "hansal", "krish")
for index, j in enumerate(name, start=1):
    print(
        index, j
    )  # it's shows 1 jeevan like that others normally jeevan is 0 index but we say python to start from 1 so using this we can change the indexing position of it's.
    print(
        f"{index+1}: {j}"
    )  # this also we can use but it's give 1:jeevan instead of1 jeevan.
