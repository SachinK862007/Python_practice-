#Map function 
cube = lambda x: x * x

l = [1,5,3,6,10]
print(type(cube))
print(list(map(cube, l)))

#*args function 

def s(*args):
    sum = 0
    for x in args:
        sum += x
    return sum

print(type(s))
print(s(1,10,25,3,4,2))

#**kwaegs function

def suu(**kwargs):
    # return the kwargs dict so the caller can access keys/values
    return kwargs

print(type(suu))
res = suu(n='sk', a=19, cl='2nd sem')
print(res)               # prints the dict returned by suu
print(res.get('a'))      # access specific value with .get

#filter function

def filt(a):
    return a > 2

newl = list(filter(filt, l))
print(type(newl))
print(newl)

#reduce function 
from functools import reduce
num = [1,5,2,6,5,8,6]

redu = reduce(lambda x, y: x + y, num)
print(type(redu))
print(redu)