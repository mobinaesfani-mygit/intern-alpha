import os
from pathlib import Path


def data_dir(env=None):
    if env is None:
        env = os.environ

    home = env.get("SPENDWISE_HOME")
    path = (
        Path(home).expanduser()
        if home
        else Path.home() / ".spend-wise"
    )

    path.mkdir(parents=True, exist_ok=True)
    return path


def expenses_file(env=None):
    return data_dir(env) / "expenses.json"


def budget_file(env=None):
    return data_dir(env) / "budget.json"


def log_file(env=None):
    return data_dir(env) / "spend-wise.log"