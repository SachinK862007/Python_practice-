#Magic methods which is also called as dunder method 1 example is (__init__),..etc this is used to custmaize the behavior the objects
#this dunder methods are called automaticlly 

class Book:
    def __init__(self, title, author, no_pg):
        self.title = title
        self.author = author
        self.no_pg = no_pg
    
    def __str__(self):      #it peints string of the argument that is passed "in init dunder it will give the memory addres this str will"
        return f"{self.title} by {self.author}and has {self.no_pg}"   #"print the what ever in the memory location "

    def __eq__(self, other):        # it will check does each and every thing match in both the book 
        return self.title == other.title and self.author == other.author

    def __lt__(self,other):         #it will check the lessthan only 
        return self.no_pg < other.no_pg

    def __gt__(self,other):     #it will check the grater only 
         return self.no_pg > other.no_pg

    def __add__(self, other):       # it will add both the arguments
         return self.no_pg + other.no_pg

    def __contains__(self, keyword):            #it will check does the keyword exist or not
        return keyword in self.title or self.author or self.no_pg

    def __getitem__(self,key):          #checks for the spesafic keyword i mean it will print the item asked to 
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "no_pg":
            return self.no_pg
        else:
            return "not found invalid"

book1 = Book("The Hobbit", "J.R.R.Tolkien", 310)
book2 = Book("Harry Potter And The Philosopher's Stone", "J.K.Rowling", 233)
book3 = Book("The Lion, The Witch And The Wardrobe", "C.S.Lewis", 172)
book4 = Book("Harry Potter And The Philosopher's Stone", "J.K.Rowling", 233)


print(book1) 
print(book2)
print(book3)
print(book4)

print()

print(book1 == book2)
print(book2 == book4)

print()

print(book3 < book2)        #less than only 

print()

print(book3 > book2)    #check only grater then only 

print()

print(book3 + book2)        #adds the no. of the pages

print()

print("Hobbit" in book1)   #True

print()

print("Hobbit" in book2)    #False

print()

print(book1['title'])
print(book1['author'])
print(book1['no_pg'])
print(book1['chapter'])