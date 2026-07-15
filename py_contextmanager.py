# Practice on custom context manager in python

# Method 1

#class item:
#    def __init__(self, file, mode):
#        self.file = file
#        self.mode = mode
#
#    def __enter__(self):
#        self.file = open(self.file, self.mode)
#        return self.file
#
#    def __exit__(self, exc_type, exc_val, exc_tb):
#        self.file.close()
#
#with item('test.txt', 'r') as f:
#    print(f.read())


# Method 2

#from contextlib import contextmanager 
#
#@contextmanager
#def file(path, mode):
#    f = open(path, mode)    # this is same as __enter__
#    yield f                 # this is to return the values 
#    f.close()               # this is __exit__ 
#
#with file('test.txt', 'r') as f:
#    print(f.read())

# Method 3 

#with open("test.txt", 'r') as f:        # it will open the file and read the data and close the file autometicly 
#    print(f.read())

