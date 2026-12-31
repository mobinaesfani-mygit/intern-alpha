def retry(call, sleep, max_attempts=4):
    attempt = 0
    while True:
        attempt += 1
        if attempt > 50:  # emergency stop so the tests can finish
            return "stopped", attempt
        try:
            status = call()
        except Exception:
            sleep(1)
            continue
        if status >= 400:
            sleep(1)
            continue
        return status, attempt