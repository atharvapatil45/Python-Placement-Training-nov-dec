import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 finished")

async def task2():
    print("Tassk 2 started")
    await asyncio.sleep(1)
    print("Task 2 finished")                                                             

async def main():
    await asyncio.gather(task1(), task2())  #run both task togather

asyncio.run(main())