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

class open_file():
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()

with open_file("name.txt", "w") as f:
    f.write("testing")

print(f.closed)