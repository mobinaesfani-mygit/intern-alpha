import asyncio


async def get_all(server, ids, limit=2):
    semaphore = asyncio.Semaphore(limit)

    async def fetch(book_id):
        async with semaphore:
            return await server(book_id)

    results = await asyncio.gather(*(fetch(book_id) for book_id in ids))

    return list(results)
