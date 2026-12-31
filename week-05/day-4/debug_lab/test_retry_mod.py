import pytest
from fake_server import script
from retry_mod import retry


def test_404_not_retried():
    slept = []
    assert retry(script(404, 200), slept.append) == (404, 1)
    assert slept == []


def test_attempt_cap():
    slept = []
    assert retry(script(*[503] * 10), slept.append) == (503, 4)


def test_code_bug_goes_up():
    with pytest.raises(KeyError):
        retry(script(KeyError("oops"), 200), lambda s: None)


def test_backoff_delays():
    slept = []
    retry(script(503, 503, 503, 200), slept.append)
    assert slept == [0.5, 1.0, 2.0]
