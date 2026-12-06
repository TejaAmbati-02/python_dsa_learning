import asyncio

async def fetch_data(delay, id):
    print(f"Fetching data for ID: {id}")
    await asyncio.sleep(delay)
    print(f"Data fetched after {delay} seconds for ID: {id}")
    return {"data": "Sample data", "id": id}


async def main():
    task1 = fetch_data(2, 1)  # Create a coroutine object for ID 1
    task2 = fetch_data(2, 2)  # Create a coroutine object for

    result1 = await task1  # Await the first coroutine to get the result
    print(f"Received result for ID 1: {result1}")

    result2 = await task2  # Await the second coroutine to get the result
    print(f"Received result for ID 2: {result2}")


asyncio.run(main())