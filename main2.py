import asyncio
import time
import random
import time
import asyncio

list_url=["https://test1.ru","https://test2.ru",
"https://test3.ru","https://test4.ru","https://test5.ru"]
async def f1():
    n=random.randint(0,4)
    await asyncio.sleep(n)
    print(f'{list_url[n]},число {n}')
async def f2():
    n=random.randint(0,4)
    await asyncio.sleep(n)
    print(f'{list_url[n]},число {n}')
async def f3():
    n=random.randint(0,4)
    await asyncio.sleep(n)
    print(f'{list_url[n]},число {n}')
time_start=time.time()
async def main():
    task1=asyncio.create_task(f1())
    task2=asyncio.create_task(f2())
    task3=asyncio.create_task(f3())
    await asyncio.gather(task1,task2,task3)
asyncio.run(main())
time_end=time.time()
print(f'Время выполнения {time_end-time_start}')