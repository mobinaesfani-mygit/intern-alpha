from pathlib import Path

from spend_wise.config import (
    budget_file,
    data_dir,
    expenses_file,
    log_file,
)


def test_data_dir_custom_path():
    env = {"SPENDWISE_HOME": "/tmp/spendwise"}
    assert data_dir(env) == Path("/tmp/spendwise")


def test_data_dir_default_path():
    assert data_dir({}) == Path.home() / ".spend-wise"


def test_data_dir_empty_value():
    assert data_dir({"SPENDWISE_HOME": ""}) == Path.home() / ".spend-wise"


def test_data_dir_expanduser():
    env = {"SPENDWISE_HOME": "~/spendwise"}
    assert data_dir(env) == Path.home() / "spendwise"


def test_expenses_file():
    env = {"SPENDWISE_HOME": "/tmp/spendwise"}
    assert expenses_file(env) == Path("/tmp/spendwise/expenses.json")


def test_budget_file():
    env = {"SPENDWISE_HOME": "/tmp/spendwise"}
    assert budget_file(env) == Path("/tmp/spendwise/budget.json")


def test_log_file():
    env = {"SPENDWISE_HOME": "/tmp/spendwise"}
    assert log_file(env) == Path("/tmp/spendwise/spend-wise.log")


def test_expenses_file_default():
    assert expenses_file({}) == Path.home() / ".spend-wise" / "expenses.json"


def test_budget_file_default():
    assert budget_file({}) == Path.home() / ".spend-wise" / "budget.json"


def test_log_file_default():
    assert log_file({}) == Path.home() / ".spend-wise" / "spend-wise.log"
