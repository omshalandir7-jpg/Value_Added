import asyncio
async def main():
    #task=asyncio.create_task(fn2())
    print("one")
    await asyncio.sleep(2)
    await fn2()

    print("four")
    await asyncio.sleep(3)
    print("five")
    await asyncio.sleep(1)

async def fn2():
    await asyncio.sleep(1)
    print("two")
    await asyncio.sleep(4)
    print("three")

asyncio.run(main())

# import asyncio
# async def main():
#     task=asyncio.create_task(fn2())
#     task1=asyncio.create_task(fn3())
#     print("one")
#     await asyncio.sleep(2)

# async def fn2():
#     await asyncio.sleep(1)
#     print("four")
#     #await asyncio.sleep(1)
#     print("two")

# async def fn3():
#     print("five")
#     await asyncio.sleep(1)
#     print("three")

# asyncio.run(main())
