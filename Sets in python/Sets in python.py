s = {
    2,
    4,
    2,
    6,
}  # here 2 is repeated so in results so it will not show double or repeated value
print(s)
# Sets are unchangeable and unordered collection of unique elements.
info = {"name", 1, True, 2.5}
print(
    info
)  # its can contain different data types and doesn't maintain order any number can be placed in any positon see from this code
jeevan = (
    {}
)  # sets and dictionaries are both created using curly brackets but creatin empty sets created empty dictionary buts not sets so to create empty set we have to use set() function.
# print(type(jeevan))
# jeevan1 = set()#this is the correct way to create empty set
# print(type(jeevan1)) # set() inside brackets nothings should be accepted
##Sets methods in python
##add() used to add single element to the set
a = {1, 2, 3}
# a.add(4)
# print(a)
##remove()used to remove the specified element from the set
# a.remove(1) # if elements doesn't exist it's will give error
# print(a)
##update() adds multiple elements from another iterable or we can add multiple elements of our own will
a.update([4, 5, 6])  # and again we can used update() for this code
a.update(info)  # now in a variables we update info sets
print(a)
# discard() very similar to remove and used to remove elements just like remove()
a.discard(4)  # remove() that doesn't exist gives an error but it's wouldn't gives
print(a)
##pop() removes and returns one elements from a set or removes any arbitary elements(any elements) sets pop() methods removes any elements because sets are unordered
# list pop() removes the last elements but in sets it removes any elements because sets are unordered
se = {1, 3, 2, 45}
je = se.pop()  # it will removes any elements from the set
print(je)  # it will be either any any one elements from the originals set
print(se)  # it's will show the remaining elements
##clear() removes all elements of sets
j = {2, 3, 1, 9}
j.clear()
print(j)  # it's will gives set() as a output
##copy() creates a copy of the set
f = {3, 8, 2, 4}
d = f.copy()  # we had done already before
print(d)
##Mathematical set methods they are extremely important
##union() combines two sets and make one set
s = {1, 2, 3, 4}
k = {5, 6, 7, 8, 9, 0}
# print(s.union(k))
# print(s|k)# this boths are same
##intersection() returns only elements that exist in both sets
# print(f.intersection(s))
# print(f&s) #boths are same
##symmetric_difference() returns elements that are not same in boths sets it's is like a only and b only elements
# print(s.symmetric_difference(f))
# print(s^f)#boths are same
##difference() returns elements that are only in the first set and not in second one
# print(s.difference(k))#only set s print
# print (s - k)# boths are same
##Methods that modify the original set
##update() adds elements from another set to the original sets
# aa = {1,2,3,5}
# bb = {3,2,5,2}
# aa.update(bb)# add bb sets in aa set but no dublicate
# aa |= bb# this was also same as above
# print(aa)
##intersection_update() it's keep only the common elements inside the original set
# q = {1,2,3,4,5}
# p = {3,4,9,0}
# q.intersection_update(p)# now q will only have common elements of boths sets
# print(q)#q has  only common elements of boths sets
# p.intersection_update(q)# both this and above are same
# print(p)# both are same
# q &= p # this is also same as intersection_update
# y = {10,20,30}# we can also do like this because in sets indexing doesn't work
# z = list(y)
# print(z[0])
##difference_update - it's simple in differene() we should make a new set e.g c=a.difference(b) now difference is in new set c but no effect in a but in difference_update a is effected
rrr = {1, 2, 3}
uuu = {4, 2, 1}
rrr.difference_update(uuu)  # now rrr is effected
print(rrr)
# shortcut a -=b
##symmetric_difference_update() -changes the original set so it contains elements that are in either set but not both common elements simply combines and create a new set without common
# ab = {1,2,3}
# ba = {2,4,6,3}
# ab.symmetric_difference_update(ba)
# print(ab)
# shortcut - ab ^=ba# this also same
## Checking relationships between set
##These methods don't change the sets just check given sets and give True and False as a output
##isdisjoint()- joint means common elements and disjoint means no common and isdisjoint checks wheather given sets have common
# ww = {1,2,3}
# pp = {4,5,6}
# print(ww.isdisjoint(pp))#gives True due to no common elements
##issubset()-checks wheather one set is completely contained inside another set means one set all elements exists in another set
# mm= {1,2,3}
# nn = {3,2,1}
# print(mm.issubset(nn))
# print(mm<=nn)#boths are same
##issuperset()-just opposite of issubset because in issubset it's say that everything in a is also in b but issuperset say that everything in b is also contains in a just opposite
# an={1,2,3,4}
# an1={1,2}
# print(an.issuperset(an1))
# print(an>=an1)#boths are same
##in operation -check wheather an elements exist in a set
# numbers = {10,20,40}
# print(40 in numbers)#it's means is 40 exist in numbers if yes then True if not then False
# print(50 not in numbers)#it's checks wheather 50 exists in numbers if not False or True
##len(),min(),max(),sum() - these are not techinally sets methods but works in sets
# al = {10,20,30,40,50}
# print(len(al))
# print(min(al))
# print(max(al))
# print(sum(al))#these all methods works in sets
##sorted()-a set doesn't have a .sort() method so we use sorted() in sets
# all = {2,1,5,3}
# print(sorted(all))#results in list form not set
##normal operation returns a results but _update() operation changes the original set
##frozenset are built-in function not a set method
##frozenset() it's a set that are like a set, but immutable means no changes
##set and frozenset are both unordered collection of unique elements but boths are different python types but based on the same mathematical idea.
aaa = {1, 3, 2, 5}  # normal set
bbb = frozenset([1, 2, 3])  # frozenset no changeable
##len(),copy,union,difference,symmetric_intersection,isdisjoint,issubset,issuperset,intersection are only frozenset methods that are available
##this methods doesn't change the original set but returns a output shows in a new frozenset
aaaa = frozenset([1, 2, 3])
bbbb = frozenset([2, 3, 6])
cccc = frozenset((1, 2, 3, 4))  # frozenset can be created using tuple also,
dddd = frozenset({1, 2, 3, 4})  # can be created using ditionary
eeee = frozenset("hello,jeevan")  # can be created using string
# print(aaaa.union(bbbb))#same as normal set union
# print(aaaa.intersection(bbbb))#same
# print(eeee)
# results are frozenset type not set type and others method change the original set but frozen don't
##python see that in frozenset([]) tell takes these values from the list and make a frozenset from them
