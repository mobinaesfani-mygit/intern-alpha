import asyncio

from fetch_many import fetch_many, fetch_one, server


def test_ok():
    result = asyncio.run(fetch_one(server, 1))
    assert result == ("ok", "Atomic Habits")


def test_timeout():
    result = asyncio.run(fetch_one(server, 3, timeout=0.2))
    assert result == ("timeout", None)


def test_missing():
    result = asyncio.run(fetch_one(server, 99))
    assert result == ("missing", None)


def test_limit():
    for limit in (1, 2, 3):
        active = 0
        peak = 0

        async def fake_server(book_id):
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.01)
            active -= 1
            return {"id": book_id, "title": "x"}

        asyncio.run(fetch_many(fake_server, range(6), limit=limit))
        assert peak == limit
