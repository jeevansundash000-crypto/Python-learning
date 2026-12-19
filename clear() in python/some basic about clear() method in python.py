#clear() method is a built-in method available for a certain python collection data types like lists,dict,sets etc. It is used to remove all the elements from the collectio in python. It's doesn't takes any parameters and return None. It is used to clear the collection data type and make it empty.
#for e.g we have a list containing 5 elements e.g:-
num = [1,2,3,4,5]
num.clear()
print(num)
#In initial num has 5 elements but clear() removes all of it and show empty list[] but the variables or list is still exists.
#clear() removes the all elements while del can delete the variable itself and remove can remove one elements only.
#clear() method is available for three major python collection types: list,dict,sets etc.
#It's doesn't work with tuples or strings cause they are immutable.

numb = [1,2,3,5]
result = numb.clear()
print(result)#this returns None cause clear() modifies the original list(clear all the elements) directly and doesn't return the modified list.
