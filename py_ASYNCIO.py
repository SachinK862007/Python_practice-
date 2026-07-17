# Coroutines & asyncio programming 

import asyncio

async def fetch(delay):
    print("Fetching data...")
    await asyncio.sleep(delay)
    print("Data Fetching")
    return {'data': 'Some data'}

    
# coroutine function 
async def main():
    print("start of main coroutine")
    task = fetch(2)
    #await the fetch coroutine, and this await is used inside the async function only 
    result = await task
    print(f"Received result: {result}")
    print("End of main coroutin")

# Run the main coroutine
asyncio.run(main())


# example 2 

async def fetch(delay, id):
    print("Fetching data.... id: ", id)
    await asyncio.sleep(delay)
    print("Data fetching, id", id)
    return {"data": "some data", "id": id}

async def main():
    task1 = fetch(2, 1)
    task2 = fetch(2, 2)

    result = await task1
    print(f'Received result: {result}')

    result2 = await task2
    print(f'Received result: {result}')

    
asyncio.run(main())

# example 3

async def fetch(id, sleep_time):
    print(f"Coroutine {id} starting to fetch data.")
    await asyncio.sleep(sleep_time)
    return {"id": id, "data": f"Sample data from coroutine {id}"}

async def main():
    #create tasks for running coroutines concurrently
    task1 = asyncio.create_task(fetch(1, 2))
    task2 = asyncio.create_task(fetch(2, 3))
    task3 = asyncio.create_task(fetch(3, 1))

    result1 = await task1
    result2 = await task2
    result3 = await task3

    print(result1, result2, result3)

asyncio.run(main())

# example 4 using gather function 

async def fetch(id, sleep_time):
    print(f"Coroutine {id} starting to fetch data.")
    await asyncio.sleep(sleep_time) #Simulate a network request or IO operation 
    # Return some data as a result
    return {"id": id, "data": f"Sample data from coroutine {id}"}

async def main():
    # Run coroutines concurrently and gather their return values
    results = await asyncio.gather(fetch(1, 2), fetch(2, 1), fetch(3, 3))

    #process the result 

    for result in results:
        print(f"Received result: {result}")

asyncio.run(main())

# example 5 using taskgroup

async def fetch(id, sleep_time):
    print(f'Coroutine {id} starting to fetch data')
    await asyncio.sleep(sleep_time)     # Simulate a network request or IO operation

async def main():
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for i, sleep_time in enumerate([2, 1, 3], start = 1):
            task = tg.create_task(fetch(i, sleep_time))
            tasks.append(task)

# After the Task Group block, all tasks have completed 
results = [task.result() for task in tasks]

for result in results:
    print(f'Received result: {result}')


asyncio.run(main())

# example 6 using future function

async def set_future(future, value):
    await asyncio.sleep(2)
    future.set_result(value)
    print(f'Set the future result to: {value}')

async def main():
    # create a future object
    loop = asyncio.get_running_loop()
    future = loop.create_future()

    # Schedule setting the future result
    asyncio.create_task(set_future(future, 'Future result is ready')) 

    #wait for the future result
    result = await future
    print(f'Received future result: {result}')

asyncio.run(main())

# example 7 synchronization prematives 

# A shares variable 
shared_resource = 0

# An asyncio lock
lock = asyncio.Lock()

async def modify():
    global shared_resource
    async with lock:
        # critical section starts 
        print(f'Resourc before modification: {shared_resource}')
        shared_resource += 1
        await asyncio.sleep(1)
        print(f'Resourc after modification: {shared_resource}')
        #critical section end

async def main():
    semaphore = asyncio.Semaphore(2)    #allow 2 concurrent accesses
    await asyncio.gather(*(modify() for _ in range(5)))


asyncio.run(main())


