def parse_response(raw):
    raw = raw.replace("\r\n", "\n").replace("\n", "\r\n")

    head, _, body = raw.partition("\r\n\r\n")
    lines = head.split("\r\n")

    status = int(lines[0].split(" ", 2)[1])

    headers = {}

    for line in lines[1:]:
        name, _, value = line.partition(":")
        headers[name.strip().lower()] = value.strip()

    return status, headers, body
