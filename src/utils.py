import asyncio
import logging

# Configurar o logging
logging.basicConfig(level=logging.INFO)

async def rate_limiter(tasks, rate):
    semaphore = asyncio.Semaphore(rate)
    for task in tasks:
        async with semaphore:
            asyncio.create_task(task)
            await asyncio.sleep(1 / rate)
