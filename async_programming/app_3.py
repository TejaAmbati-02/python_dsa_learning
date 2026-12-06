import asyncio

async def fetch_data(id, sleep_time):
    print(f"Coroutine {id} starting to fetch data...")
    await asyncio.sleep(sleep_time)
    return {"id": id, "data": f"Sample data for coroutine {id}"}


async def main():
    task1 = asyncio.create_task(fetch_data(1, 2))  # Create a task for coroutine 1
    task2 = asyncio.create_task(fetch_data(2, 3))  # Create a

    result1 = await task1  # Await the first coroutine to get the result

    result2 = await task2  # Await the second coroutine to get the result
    print(result1, result2)
 
    task3 = asyncio.create_task(fetch_data(3, 1))  # Create a task for coroutine 3
    result3 = await task3  # Await the third coroutine to get the result
    print(result3)


asyncio.run(main())