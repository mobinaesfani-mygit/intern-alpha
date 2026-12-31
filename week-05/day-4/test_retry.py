import random

import pytest

from fake import script
from retry import call_with_retry


def run(*outcomes, **options):
    slept = []
    result = call_with_retry(script(*outcomes), slept.append, **options)
    return result, slept


def test_permanent_error_is_not_retried():
    assert run((404, {})) == ((404, 1), [])


def test_stops_at_max_attempts():
    result, slept = run(*[(503, {})] * 4)
    assert result == (503, 4)
    assert slept == [0.5, 1.0, 2.0]


def test_backoff_then_success():
    result, slept = run(TimeoutError(), (503, {}), (200, {}))
    assert result == (200, 3)
    assert slept == [0.5, 1.0]


def test_retry_after_is_capped():
    result, slept = run((429, {"retry-after": "100"}), (200, {}))
    assert result == (200, 2)
    assert slept == [8.0]


def test_deadline_stops_without_sleeping():
    busy = (503, {"retry-after": "100"})
    result, slept = run(busy, busy, deadline=10.0)
    assert result == (503, 2)
    assert slept == [8.0]


def test_code_bug_is_raised():
    with pytest.raises(ValueError):
        run(ValueError("bug"))


if __name__ == "__main__":
    busy = (503, {"retry-after": "100"})
    print("permanent", *run((404, {})))
    print("backoff", *run((503, {}), (503, {}), (200, {})))
    print("retry-after", *run((429, {"retry-after": "3"}), (200, {})))
    print("budget", *run(busy, busy, deadline=10.0))
    first = run((503, {}), (503, {}), (200, {}), rng=random.Random(1))
    second = run((503, {}), (503, {}), (200, {}), rng=random.Random(1))
    print("same jitter twice:", first == second)
