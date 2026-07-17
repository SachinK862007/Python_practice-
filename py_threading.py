# Practicing with the threading and multiprocessing

import concurrent.futures
import threading
import time

#the normal type of program 

start = time.perf_counter()

def do_something():
    print('Sleeping 1 second...')
    time.sleep(1)
    print('Done sleeping...')

do_something()
do_something()

finish = time.perf_counter()
print(f'Finish in {round(finish-start, 2)} second(s)')

# the same example using the threading function 

start = time.perf_counter()

def do_something():
    print('Sleeping 1 second...')
    time.sleep(1)
    print('Done sleeping...')

# manual threading

t1 = threading.Thread(target = do_something)
t2 = threading.Thread(target = do_something)

t1.start()
t2.start()

t1.join()
t2.join()

# creating threading using the loop

threads = []
for _ in range(10):
    t = threading.Thread(target = do_something)
    t.start()
    threads.append(t)

for thread in threads:
    thread.join()

finish = time.perf_counter()
print(f'Finish in {round(finish-start, 2)} second(s)')

#passing the arguments 

start = time.perf_counter()

def do_something(seconds):
    print(f'Sleeping {seconds} second...')
    time.sleep(seconds)
    return f'Done sleeping...{seconds}'


with concurrent.futures.ThreadPoolExecutor() as executor:
    # manual way of using 

    f1 = executor.submit(do_something, 1)
    f2 = executor.submit(do_something, 1)

     using the loop to do multiple times using list comprencition
    secs = [5, 4, 3, 2, 1]  #passing the seconds to see the diffrence
    secs = [1, 2, 3, 4, 5] 
    results = [executor.submit(do_something, sec) for sec in secs]
    
    results = executor.map(do_something, secs)      # using map function to match the outcome

    for result in results:
        print(result)

    for f in concurrent.futures.as_completed(results):
        print(f.result())

    #manual way of output

    print(f1.result())
    print(f2.result())

threads = []

# creating threading using the loop

for _ in range(10):
    t = threading.Thread(target = do_something, args = [1.5])
    t.start()
    threads.append(t)

for thread in threads:
    thread.join()

finish = time.perf_counter()
print(f'Finish in {round(finish-start, 2)} second(s)')

# Multithreading 

import threading
import time 

def walk():
    time.sleep(8)
    print("u have finished walking the dog")

def take():
    time.sleep(2)
    print("u take out the trash")

def get():
    time.sleep(4)
    print("u get the mail")


c1 = threading.Thread(target = walk)
c1.start()

c2 = threading.Thread(target = take)
c2.start()

c3 = threading.Thread(target = get)
c3.start()

c1.join()
c2.join()
c3.join()

print("All complete!")  # i u dont use the ".join function" this statement will be displayed 1st