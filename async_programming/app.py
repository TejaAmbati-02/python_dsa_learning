import asyncio


async def fetch_data(delay):
    print("Fetching data...")
    await asyncio.sleep(delay)
    print("Data fetched after", delay, "seconds")
    return {"data": "Sample data"}

async def main():
    print("Start of main coroutine")
    task = fetch_data(2)  # Create a coroutine object
    print("End of main coroutine")
    result = await task  # Await the coroutine to get the result
    print(f"Received result: {result}")



# print(main()) # -> Return coroutine object
# Run the main coroutine
asyncio.run(main())