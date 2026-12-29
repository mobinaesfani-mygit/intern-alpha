import asyncio
import time

from fetch_many import fetch_many, server


async def main():
    start = time.perf_counter()
    results = await fetch_many(server, [1, 2, 3, 4])
    elapsed = time.perf_counter() - start

    for book_id, result in results.items():
        print(book_id, result)

    print("elapsed < 1.5:", elapsed < 1.5)


if __name__ == "__main__":
    asyncio.run(main())
