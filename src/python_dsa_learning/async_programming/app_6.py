import asyncio

async def fetch_data(future, value):
    await asyncio.sleep(2)  # Simulate a delay
    future.set_result(value)  # Set the result of the future
    print(f"Set result of the future to: {value}")


async def main():
    # Create a Future object
    loop = asyncio.get_running_loop()
    future = loop.create_future()

    # Schedule setting the future's result
    asyncio.create_task(fetch_data(future, "Future Result is ready!"))

    # Wait for the future's result
    result = await future
    print(f"Received the future's result: {result}")

asyncio.run(main())