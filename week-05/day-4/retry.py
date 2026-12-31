RETRYABLE = {429, 500, 502, 503, 504}


def is_retryable(outcome):
    if isinstance(outcome, (TimeoutError, ConnectionError)):
        return True
    return outcome in RETRYABLE


def call_with_retry(
    call, sleep, max_attempts=4, base=0.5, cap=8.0, deadline=20.0, rng=None
):
    waited = 0
    for attempt in range(1, max_attempts + 1):
        headers = {}
        try:
            status, headers = call()
            outcome = status
        except (TimeoutError, ConnectionError) as e:
            outcome = e

        if not is_retryable(outcome) or attempt == max_attempts:
            break

        retry_after = None
        for name, value in headers.items():
            if name.lower() == "retry-after" and str(value).isdigit():
                retry_after = int(value)

        if retry_after is not None:
            delay = min(cap, retry_after)
        else:
            delay = min(cap, base * 2 ** (attempt - 1))
            if rng is not None:
                delay = rng.uniform(0, delay)

        if waited + delay > deadline:
            break
        sleep(delay)
        waited += delay

    result = outcome if isinstance(outcome, int) else type(outcome).__name__
    return result, attempt
