import json


def sales_report(server):
    items, page = [], 1
    while page is not None:
        data = json.loads(server(page))
        items.extend(data["items"])
        page = data["next"]
    total = 0
    titles = []
    for o in items:
        total += int(o["price"]) - int(o["discount"] or 0)
        titles.append(o["title"])
    return json.dumps({"count": len(titles), "titles": titles, "total": total},
                      ensure_ascii=False, sort_keys=True)