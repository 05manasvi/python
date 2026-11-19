import asyncio 
async def main():
    task =asyncio.create_task(fn2())
    print("one")
    print('four')
    await asyncio.sleep(2)
    print('five')
