import asyncio

BOOKS = {1: "Atomic Habits", 2: "کار عمیق", 3: "Sapiens"}

DELAYS = {1: 0.1, 2: 0.1, 3: 5}


async def server(book_id):
    await asyncio.sleep(DELAYS.get(book_id, 0.05))

    if book_id not in BOOKS:
        raise KeyError(book_id)

    return {"id": book_id, "title": BOOKS[book_id]}


async def fetch_one(server, book_id, timeout=1.0):
    try:
        info = await asyncio.wait_for(server(book_id), timeout)

    except TimeoutError:
        return "timeout", None

    except KeyError:
        return "missing", None

    return "ok", info["title"]


async def fetch_many(server, ids, limit=2, timeout=1.0):
    gate = asyncio.Semaphore(limit)

    async def pair(book_id):
        async with gate:
            return book_id, await fetch_one(server, book_id, timeout)

    return dict(await asyncio.gather(*(pair(i) for i in ids)))
