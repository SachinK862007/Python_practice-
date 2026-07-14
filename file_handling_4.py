# using the yield function 
#this is so related to return function 
#in return function the function returns the walue and it will stop executing the next code lines
#but in yield  it will return the value and make a pause and contione executing the next code lines 

def gen_values():
    yield 1
    yield 2 
    yield 3

values = gen_values()

print(next(values))  # this will return 1 and pause the function
print(next(values))  # this will return 2 and pause the function
print(next(values))  # this will return 3  and pause the function

print(next(values)) #this will provoke the stopiteration error 
for i in values:
    print(i)    # the best way to use yield values

#example of using the yield function 

#general example of using the function 
def get_prime(start,end):
    primes = []
    for num in range(start,end + 1):
        if num < 2:
            continue
        is_prime = True
        for i in range(2,num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

val = get_prime(50, 100)
print(val)

print()
print()

# using the generator 
def gen_prime(start,end):
    for num in range(start,end + 1):
        if num < 2:
            continue
        is_prime = True
        for i in range(2,num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
val2 = gen_prime(50, 100)

for i in val2:
    print(i)


