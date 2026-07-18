"""
import os
# r = read    "this will show the error if the file does not exist"
# a = append    ""
# w = write
# x = create 

f = open("name.txt")            #open function opens the file 
f2 = open("test.txt")
#print(f.read())
#print()
#print(f2.read())
#
print(f.readline())     #this will read one line at a time 

for l in f:     #this will print every single line ine by one  this is kind of readline()
    print(l)   

f.close()     #this will close the file its mandotry to close 

#Append it is to add somthing in to the file 

f3 = open("name.txt", "a")
f3.write("Neil")
f3.close()

f4 = open("name.txt")
print(f4.read())
f4.close()

#Write (Overwrite)

f = open("context.txt", "w")
f.write("I have deleted all the names")
f.close()

f = open("context.txt")
print(f.read())
f.close()

# creating the file using the os library using "x"

if not os.path.exists("dave.txt"):      #creats the file 
    f = open("dave.txt", "x")
    f.close()

if os.path.exists("dave.txt"):          #delits the file 
    os.remove("dave.txt")
else:
    print("file does not exists")

"""

#One example for thr file handling unsing the class and objects
from contextlib import contextmanager

#class open_file():         # without using the contextmanager decorator 
#    def __init__(self, filename, mode):
#        self.filename = filename
#        self.mode = mode
#
#    def __enter__(self):
#        self.file = open(self.filename, self.mode)
#        return self.file
#
#    def __exit__(self, exc_type, exc_val, exc_tb):
#        self.file.close()

@contextmanager         #using the contextmanager decorater
def open_file(file, mode):
    try:
        f = open(file, mode)
        yield f
    finally:
        f.close()


with open_file("name.txt", "w") as f:
    f.write("testing")

print(f.closed)

"""
#we can also use the OS library also to do htis task 

import os

cwd = os.getcwd()        #this will give the current working directory
os.chdir('name of the directory 1')        #this will change the current working directory to the given path
print(os.listdir())        #this will list all the files in the current working directory
os.chdir(cwd)        #this will change the current working directory to the given path

cwd = os.getcwd()        
os.chdir('name of the directory 2')        #this will change the current working directory to the given path   
print(os.listdir())        
os.chdir(cwd)  

"""
"""
# The other methid of the same work above using the contextmanager decorator

@contextmanager
def change_dir(destination):
    try:
        cwd = os.getcwd()
        os.chdir(destination)
        yield
    finally:
        os.chdir(cwd)

with change_dir('name of the directory 1'):
    print(os.listdir())

with change_dir('name of the directory 2'): 
    print(os.listdir())
    
""" 