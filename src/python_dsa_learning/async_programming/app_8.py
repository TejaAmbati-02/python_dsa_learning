import asyncio

async def access_resource(semaphore, resource_id):
    async with semaphore:
        print(f"Accessing resource {resource_id}...")
        await asyncio.sleep(2)  # Simulate some work with the resource
        print(f"Releasing resource {resource_id}.")


async def main():
    semaphore = asyncio.Semaphore(2)  # Limit to 2 concurrent accesses
    await asyncio.gather(
        *(access_resource(semaphore, i) for i in range(5))  # Access 5 resources concurrently
    )


asyncio.run(main())