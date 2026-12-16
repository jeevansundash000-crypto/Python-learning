##Secret code is used where we write any normal text(encodes) into secret code and decodes it back using special rules
###Rules for Encoder are:-
##1)method-1:If the word contains at least 3 characters e.g hat or hats any others,
# remove the first char and add(append) it to last,
# now add 3 random char at the beginning and last,
##2)method-2:If the word contains less than 3 char then reverse it e.g hi = ih.
###Rules for Decoder are:-
##1)method-1:If the word contains at least three char then remove 3 char from the beginning and last,
# Take that last char and put it into front e.g xyzeevanjabc =eevanj=jeevan.
##2)method-2:If the word contains fewer than 3 char simply reverse it's.
###.join() is used to join strings, only strings not int or others.
# It's used in list,tuples,sets and dict
a = ["I", "am", "a", "good coder."]  # for list
b = " ".join(
    a
)  # " " means 1 gaps between each word we can do like this also "-","  ","".
print(b)
c = ("I", "am", "a", "successed person.")  # for tuples
d = "-".join(c)
print(d)
e = {"I", "am", "no.", "one"}  # sets are unordered so no guaranteed of ordered.
print("".join(e))
g = {"Name": "jeevan sundash", "age": 18.0}
h = "  ".join(g)  # it's will gives keys only not it's value
i = {"Class": 11, "Address": "Belbari-8,morang,Radhnagar"}
print(" ".join(i.values()))  # it's will gives values only not it's keys.
