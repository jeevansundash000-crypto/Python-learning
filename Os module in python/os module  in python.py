# os module in python is a built in library that provides functions for interacting with the operating systems. It allows us to perform a wide variety of tasks such as reading , writing files, interacting with the file system and running system commands.
# It's let's python to communicate with our computer operating's system
# with os module we can work with folders,find files,create file ,get the current location, change folders ,delete files and folders ,get information about the computer and many more.
import os  # means i want to use os module

# print(os.getcwd())# os the module ,dots . means get somthing from os and getcwd() gets current working directory(folders) means where we are currently working in our computer or tell me which folder python is currently working in.
# print(os.listdir())# it's show the files and folders in the current working folders e.g python missions for us.
# print(os.listdir("C:\\Users\\ASUS\\Desktop"))#using this we can see the contents or software or apps of our desktop.


import os

os.makedirs("data", exist_ok=True)

print("Data folder is located at:")
print(os.path.abspath("data"))


import os

print(os.getcwd())
print(os.path.abspath("data"))
