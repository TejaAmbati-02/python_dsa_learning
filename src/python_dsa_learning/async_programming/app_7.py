import asyncio

# Shared data structure to store results
shared_resource = 0

lock = asyncio.Lock()  # Lock to ensure thread-safe access to shared_data

async def modify_shared_resource():
    global shared_resource
    async with lock:
        print(f"Resource before modification: {shared_resource}")
        shared_resource += 1 # Modify the shared resource
        await asyncio.sleep(1)  # Simulate an IO operation
        print(f"Resource after modification: {shared_resource}")
        # Critical section ends here, lock is released automatically


async def main():
    await asyncio.gather(*(modify_shared_resource() for _ in range(5)))  # Run multiple coroutines concurrently


asyncio.run(main())