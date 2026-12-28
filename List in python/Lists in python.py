  # marks = [3, 5, 8,"jeevan",True]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(marks[2])
# print(marks[3])
# print(marks[4])
# print(len(marks))
# colour = ["Red, yellow, orange, blue"]
# print(colour)
# colour = ["Red","yellow","orange", "blue"]
# print(colour)
# Negative indexing
# print(marks[-3])
# print(marks[length of marks-3])
# print(marks[4-3])
# if "jeevan" in marks:
    # print("yes")
# else:
    # print("No")

if "jee" in "jeevan":
    print("yes")
words = [1,2,3,4,"jeevan","sundash"]
##modifying elements/mutable
words[1] = 5
print(words)
##append()/adding elements
# words.append(5)
# print(words)
##insert()/adding an item in a specific position
# words.insert(3,7)
# print(words)
## extend()/adding an items from another list
# a = [1,2]
# b = [3,4]
# a.extend(b)
# print(a)
##remove()/removing elements
# a.remove(2)
# print(a)
##del/deletes an item or the entire list
letters = ["a","b","c"]
del letters[1]
print(letters)
##list slicing/slicing extracts parts of a list based on its  indexing positionj
# print(letters[1:2])
# print(letters[:2])
# print(letters[1:])
# print(letters[-1])
# print(letters[:-1])
# print(letters[-1:])
# print(letters[:])
##reverse()/simply reverse the items in lists
places = ["Belbari","Morang","Betana","Simsar"]
places.reverse()
print(places)
##sort()/arrange item in asending order
# prime_numbers = [4,2,1.8,8,9.1]
# prime_numbers.sort()
# prime_numbers.reverse()
# print(prime_numbers)
##Jumps index 
#subject = [1,2,3,8,7,5]
#print(subject[1:4:2])#here 2 is the jumps index
##List Comprehension is way of writing list inside varibles
lst = [ a*a for a in range(5)]
print(lst)
##copy()/copy one list item and put it to another it's is legally method that should be used
l = [1,2,3,4]
num = l.copy()
num[0] = 0
print(l)
print(num)
j = [0,3,7,2,1,6]
j.sort(reverse=True)#descending order data arrange
j.sort(reverse=False)#ascending order "  " "   "
print(j)
##index()/it's used to find the position of list item and says it's positive indexing position
a = [0,3,1,1,1,7,5]
# print(a.index(7))
##count()/count the items inside the list used to find the repeated value inside the list
# print(a.count(1))
b = [222]
a.insert(2,4)
a.extend(b)
print(a)