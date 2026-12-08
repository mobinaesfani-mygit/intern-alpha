from parser import parse_response


def test_colon_in_value():
    raw = "HTTP/1.1 301 Moved\r\nLocation: https://a.com/x:y\r\n\r\n"

    status, headers, body = parse_response(raw)

    assert status == 301
    assert headers["location"] == "https://a.com/x:y"
    assert body == ""


def test_lowercase_names():
    raw = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: application/json\r\n"
        "X-Trace-ID: abc123\r\n"
        "\r\n"
        "{}"
    )

    _status, headers, _body = parse_response(raw)

    assert "content-type" in headers
    assert "x-trace-id" in headers
    assert "Content-Type" not in headers


def test_numeric_status():
    raw = "HTTP/1.1 404 Not Found\r\n\r\n"

    status, _headers, _body = parse_response(raw)

    assert status == 404
    assert isinstance(status, int)


def test_full_body():
    body = "first line\r\n\r\nsecond line\nthird line"
    raw = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\n" + body

    _status, _headers, parsed_body = parse_response(raw)

    expected_body = "first line\r\n\r\nsecond line\r\nthird line"

    assert parsed_body == expected_body
    assert "second line" in parsed_body
