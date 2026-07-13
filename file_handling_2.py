# os module and pathlib module 

import os       #this is working with the strings for the paths 
from pathlib import Path           #the files are consider as the objects rather than strings "its a capital letterd word (Path)"


#print(Path.cwd())  #this prints my correbnt working director 
#
#print()
#
#for p in Path().iterdir():      #this will peint all the files and folders from the directory 
#    print(p)
#
#print()

#my_file = Path("test.txt")
#my_dir = Path("Python_practice-")
#
## this is to print the directory 
#print(my_dir)
#print(my_file)
#
#print()
#
##this is to print the name of the directory same as above example 
#print(my_dir.name)
#print(my_file.name)
#
#print()
#
##this is to print the extensions of the directory like (.pdf, .txt, .py, etc...)
#
#print(my_dir.suffix)        #we dobt have an extension for this directory 
#print(my_file.suffix)       #we have a extention for this file (.txt)
#
#print()
#
##to print the name of the directory or the file without any extention 
#
#print(my_dir.stem)
#print(my_file.stem)
#
##this is to create a file in the directory but it physicaly wont be created there are two methods to do this 

#new_file = my_dir / "new_file.txt"    #method 1 using the " / " 
#new_file = my_dir.joinpath("new_file.txt")      #method 2 using the '.joinpath()'

#this is to check is it created or not 

#print(my_dir)
#print(my_file)
#print(new_file)     #this file does not exise 
#
##this will show did it actuly created using ".exists()"
#
#print(my_dir.exists())
#print(my_file.exists())
#print(new_file.exists())

#this will show the parenth path using ".parent"

#print(my_dir.parent)     # show " . " if this is in the same directory
#print(my_file.parent) # show " . " if this is in the same directory 
#print(new_file.parent)  #this will show in which directory does it exists 
#print(new_file.parent.parent)  # this will go the directory and show " . "
#
#print()
## this will show the absalute path locaton of the file or directory using ".absolute()"
#
#print(my_dir.absolute())     #if the parent is not used and only absolute is used it will show the true path of the file or directory 
#print(my_file.parent.absolute()) 
#print(new_file.parent.absolute())   
#print(new_file.parent.parent.absolute()) 
#
#print()

# using the .resolve()

#p = Path("..").absolute()   # this gives the directory path 
#p1 = Path("..").resolve()   #this gives the path of the parent directory
#p2 = Path(__file__).resolve() #this gives the exact path of the file that i'm workng 
##p3 = Path(__file__).resolve().parent #this gives the exact parent path that the file exists in which i am working on 
##p3 = Path("~/dotfiles").resolve()   #this will show thw home directory and then dotfiles 
#p3 = Path("~/dotfiles").expanduser()   #this will show thw home directory and then dotfiles 
## p3 = Path.home() / "dotfiles"     #works the same as above 
#print(p)
#print(p1)
#print(p2)
#print(p3)

#using the glob method to aciss the files in the dotfiles

dotfiles = Path.home() / "dotfiles"

for p in dotfiles.rglob("*vscode", case_sensitive = False):
    print(p)