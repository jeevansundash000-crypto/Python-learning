def welcome():
    print("You are welcome in my file")

if__name__=="__main__":#so when we use this in one file and run that file then def only print once in only that file and if we run import jeevan in another file then it's will not print twice.
    
    #welcome()
    

# import jeevan  # this two code line 6 and 8 are should be another file but i make it here for just for not be confused

# jeevan.welcome  # here that def line and import code should be in different file name jeevan and anything for def so baically when we run it two same output show even they are is in separate file so we use if__name__=="__main__" in python.
# let's learn __name__ it's python automatically gives every .py file a special variable called __name__ .
#Baically when we import our file from another file and that file we def also include then when we run that file from import contain file then it's will print twice so inorder to avoid that problem and only print for that file not both file together we use if__name__=="__main__" in python.
print(__name__) #this say that if__name__=="__main__" from which file it's contain then it will show __main__ in if file but if not then (__name__) will gives the file name.
#this is very useful when making a large number of files,program .

