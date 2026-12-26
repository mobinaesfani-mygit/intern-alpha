import random

PIECES = [
    "Byte",
    "8",
    "",
    " ",
    '"',
    ",",
    "|",
    "number",
    "video",
    "text",
    "\r",
    "\n",
    "nan",
    "inf",
    "6e23",
]


def fuzz_import(importer, seed, rounds=200):
    gen = random.Random(seed)
    crashes = []

    for _ in range(rounds):
        lines = ["front,back,kind"]
        for _ in range(gen.randint(0, 6)):
            pieces = [gen.choice(PIECES) for _ in range(gen.randint(1, 4))]
            lines.append(",".join(pieces))
        text = "\n".join(lines)

        try:
            importer(text)
        except Exception as err:  # noqa: BLE001
            crashes.append((text, repr(err)))

    return crashes
