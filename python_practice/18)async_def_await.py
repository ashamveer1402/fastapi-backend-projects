import asyncio

async def fetch_item(item_id : int, delay : float)->str:
    await asyncio.sleep(delay)
    return f"{item_id} ready"


async def main() ->None:
    results=await asyncio.gather(fetch_item(1,0.2),fetch_item(2,0.1))

    for r in results:
        print(r)


asyncio.run(main())