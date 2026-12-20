import json
import os
from pathlib import Path

from fake_server import server


def parse_page(text):
    data = json.loads(text)
    if (
        not isinstance(data, dict)
        or not isinstance(data.get("items"), list)
        or "next" not in data
    ):
        raise ValueError("bad page")
    return data["items"], data["next"]


def fetch_all(server, max_pages=50):
    items = []
    page = 1
    seen = set()
    calls = 0
    while page is not None:
        if page in seen:
            raise RuntimeError("page loop")
        if calls >= max_pages:
            raise RuntimeError("too many pages")
        seen.add(page)
        calls += 1
        batch, page = parse_page(server(page))
        items.extend(batch)
    return items


def to_rows(items):
    rows, skipped = [], 0
    for it in items:
        if (
            isinstance(it, dict)
            and isinstance(it.get("id"), int)
            and it.get("title")
            and isinstance(it.get("price"), int)
        ):
            rows.append((it["id"], it["title"], it["price"]))
        else:
            skipped += 1
    rows.sort(key=lambda r: r[0])
    return rows, skipped


def catalog_json(rows, skipped):
    books = [{"id": i, "title": t, "price": p} for i, t, p in rows]
    data = {"count": len(books), "skipped": skipped, "books": books}
    return json.dumps(data, ensure_ascii=False, sort_keys=True)


def get_api_key(env, name):
    return env.get(name) or None


def mask(key):
    if len(key) <= 4:
        return "*" * len(key)
    return "*" * (len(key) - 4) + key[-4:]


def main(env):
    key = get_api_key(env, "BOOKS_API_KEY")
    if not key:
        print("missing BOOKS_API_KEY")
        return
    print("using key", mask(key))
    rows, skipped = to_rows(fetch_all(server))
    Path("catalog.json").write_text(catalog_json(rows, skipped), encoding="utf-8")
    print(f"wrote catalog.json: {len(rows)} books, {skipped} skipped")


if __name__ == "__main__":
    main(os.environ)
