RETRYABLE = {429, 500, 502, 503, 504}


def is_retryable(outcome):
    if isinstance(outcome, (TimeoutError, ConnectionError)):
        return True
    return outcome in RETRYABLE


def retry(call, sleep, max_attempts=4):
    for attempt in range(1, max_attempts + 1):
        try:
            outcome = call()
        except (TimeoutError, ConnectionError) as e:
            outcome = e

        if not is_retryable(outcome) or attempt == max_attempts:
            break
        sleep(min(8, 0.5 * 2 ** (attempt - 1)))

    result = outcome if isinstance(outcome, int) else type(outcome).__name__
    return result, attempt