import sys

FAMILY = {
    2: "success",
    3: "redirect",
    4: "client error",
    5: "server error",
}


def parse_status_line(line):
    version, status, reason = line.split(" ", 2)
    return version, int(status), reason


def parse_headers(lines):
    headers = {}

    for line in lines:
        name, _, value = line.partition(":")
        headers[name.strip().lower()] = value.strip()

    return headers


def parse_response(raw):
    head, _, body = raw.partition("\r\n\r\n")
    lines = head.split("\r\n")

    _version, status, _reason = parse_status_line(lines[0])

    return status, parse_headers(lines[1:]), body


def peek_report(raw):
    status, headers, body = parse_response(raw)

    size = len(body.encode("utf-8"))

    report = [f"status: {status} ({FAMILY.get(status // 100, 'unknown')})"]

    if "content-type" in headers:
        report.append("content-type: " + headers["content-type"])

    report.append(f"body: {size} bytes, {len(body)} chars")

    declared = headers.get("content-length")

    if declared is not None and int(declared) != size:
        report.append(f"WARNING: content-Length says {declared}, body has {size} bytes")

    return report


def main(argv):
    if len(argv) < 2:
        print("usage: python http_peek.py <file>")
        return 2

    with open(argv[1], encoding="utf-8") as file:
        raw = file.read()

    raw = raw.replace("\r\n", "\n").replace("\n", "\r\n")

    print(f"== {argv[1]}")

    for line in peek_report(raw):
        print(line)

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
