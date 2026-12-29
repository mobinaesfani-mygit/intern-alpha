import asyncio
import time

from client import get_all


def test_no_coroutine_in_result():
    async def fake_server(book_id):
        await asyncio.sleep(0.01)
        return book_id

    result = asyncio.run(get_all(fake_server, [1, 2, 3, 4]))

    assert result == [1, 2, 3, 4]


def test_four_jobs_take_two_rounds():
    async def fake_server(book_id):
        await asyncio.sleep(0.1)
        return book_id

    start = time.perf_counter()

    result = asyncio.run(get_all(fake_server, [1, 2, 3, 4], limit=2))

    elapsed = time.perf_counter() - start

    assert len(result) == 4
    assert elapsed < 0.35


def test_peak_is_two():
    active = 0
    peak = 0

    async def fake_server(book_id):
        nonlocal active, peak

        active += 1
        peak = max(peak, active)

        await asyncio.sleep(0.05)

        active -= 1
        return book_id

    asyncio.run(get_all(fake_server, [1, 2, 3, 4], limit=2))

    assert peak == 2
