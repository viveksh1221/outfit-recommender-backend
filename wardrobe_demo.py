import asyncio
async def fetch_wardrobe():
    print("fetching wardrobe...")
    await asyncio.sleep(7)
    print("wardrobe recieved..")
    return["jeans","shirt","kurta"]


    