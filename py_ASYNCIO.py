# Coroutines & asyncio programming 

import asyncio

#async def fetch(delay):
#    print("Fetching data...")
#    await asyncio.sleep(delay)
#    print("Data Fetching")
#    return {'data': 'Some data'}
#
#    
## coroutine function 
#async def main():
#    print("start of main coroutine")
#    task = fetch(2)
#    #await the fetch coroutine, and this await is used inside the async function only 
#    result = await task
#    print(f"Received result: {result}")
#    print("End of main coroutin")
#
## Run the main coroutine
#asyncio.run(main())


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