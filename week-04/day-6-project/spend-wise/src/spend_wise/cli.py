import argparse

from spend_wise.models import make_expense
from spend_wise.storage import load_expenses, save_expenses


def add_expense(args):
    expenses = load_expenses()

    next_id = max(
        (expense["id"] for expense in expenses),
        default=0,
    ) + 1

    expense = make_expense(
        next_id,
        args.amount,
        args.category,
        args.date,
        args.note,
    )

    expenses.append(expense)
    save_expenses(expenses)

    print(f"Expense added successfully. ID: {next_id}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="spend-wise",
        description="A personal expense tracker",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="spend-wise 0.1.0",
    )

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("amount")
    add_parser.add_argument("category")
    add_parser.add_argument("--note", default="")
    add_parser.add_argument("--date", default=None)
    add_parser.set_defaults(func=add_expense)

    args = parser.parse_args(argv)

    if hasattr(args, "func"):
        args.func(args)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())