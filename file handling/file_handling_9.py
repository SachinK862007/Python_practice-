# practicing how chaining of decorator works

def star_twice(func):
    def inner(*args, **kwargs):
        print("**")
        func(*args, **kwargs)
        print("**")
    return inner

def star_thrice(func):
    def inner(*args, **kwargs):
        print("***")
        func(*args, **kwargs)
        print("***")
    return inner

@star_twice
@star_thrice
def simple(myst):
    print(myst)

if __name__ == '__main__':
    simple("Python is a good example")
"""
we the output like 
**
***
Python is a good example
***
**
"""