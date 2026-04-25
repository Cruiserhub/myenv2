import asyncio
import time
import random

# 1. Сделай функцию асинхронной
async def fetch_url(url):
    delay = random.randint(1, 3)
    # 2. Здесь программа должна "уснуть", но не блокировать всё остальное
    await asyncio.sleep(delay) 
    print(f"Готово: {url}")
    return delay

async def main():
    urls = ["site1", "site2", "site3", "site4", "site5"]
    start = time.time()

    # 3. Создай список задач. 
    # Нужно вызвать fetch_url(url) для каждого url из списка urls
    tasks = [fetch_url(url) for url in urls]

    # 4. Запусти все задачи одновременно и дождись их окончания
    results = await asyncio.gather(*tasks)

    end = time.time()
    print(f"Затрачено времени: {end - start}")

# 5. Главная точка входа, которая запускает событийный цикл
if __name__ == "__main__":
    asyncio.run(main())
