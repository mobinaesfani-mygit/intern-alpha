import argparse

from spend_wise.errors import UnknownCategoryError
from spend_wise.formatting import format_report
from spend_wise.models import CATEGORIES, make_expense, parse_amount, parse_month
from spend_wise.reports import monthly_report
from spend_wise.storage import (
    load_budget,
    load_expenses,
    save_budget,
    save_expenses,
)


def positive_int(value):
    number = int(value)

    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")

    return number


def add_expense(args):
    expenses = load_expenses()

    next_id = (
        max(
            (expense["id"] for expense in expenses),
            default=0,
        )
        + 1
    )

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


def list_expenses(args):
    expenses = load_expenses()

    if args.month:
        parse_month(args.month)
        expenses = [
            expense for expense in expenses if expense["date"].startswith(args.month)
        ]

    if args.category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"] == args.category.lower()
        ]

    if args.sort == "amount":
        expenses.sort(
            key=lambda expense: expense["amount"],
            reverse=True,
        )
    else:
        expenses.sort(
            key=lambda expense: expense["date"],
            reverse=True,
        )

    if args.limit:
        expenses = expenses[: args.limit]

    if not expenses:
        print("No expenses found.")
        return

    print(f"{'ID':<5} {'DATE':<12} {'CATEGORY':<12} {'AMOUNT':>12}  NOTE")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['id']:<5} "
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['amount']:>12,}  "
            f"{expense['note']}"
        )


def delete_expense(args):
    expenses = load_expenses()

    remaining = [expense for expense in expenses if expense["id"] != args.expense_id]

    if len(remaining) == len(expenses):
        print(f"Expense with ID {args.expense_id} not found.")
        return

    save_expenses(remaining)
    print(f"Expense {args.expense_id} deleted successfully.")


def set_budget(args):
    category = args.category.lower()

    if category not in CATEGORIES:
        raise UnknownCategoryError(f"unknown category: {args.category!r}")

    amount = parse_amount(args.amount)
    budget = load_budget()

    budget[category] = amount
    save_budget(budget)

    print(f"Budget set: {category} = {amount:,} T")


def show_budget(args):
    budget = load_budget()

    if not budget:
        print("No budgets set.")
        return

    print(f"{'CATEGORY':<15} {'BUDGET':>15}")
    print("-" * 32)

    for category, amount in sorted(budget.items()):
        print(f"{category:<15} {amount:>15,} T")


def show_report(args):
    year, month = parse_month(args.month)

    expenses = load_expenses()
    budget = load_budget()

    report = monthly_report(
        expenses,
        budget,
        year,
        month,
    )

    print(format_report(report))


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

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--month")
    list_parser.add_argument("--category")
    list_parser.add_argument(
        "--sort",
        choices=["date", "amount"],
        default="date",
    )
    list_parser.add_argument("--limit", type=positive_int)
    list_parser.set_defaults(func=list_expenses)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("expense_id", type=positive_int)
    delete_parser.set_defaults(func=delete_expense)

    budget_parser = subparsers.add_parser("budget")
    budget_subparsers = budget_parser.add_subparsers(
        dest="budget_command",
        required=True,
    )

    set_parser = budget_subparsers.add_parser("set")
    set_parser.add_argument("category")
    set_parser.add_argument("amount")
    set_parser.set_defaults(func=set_budget)

    show_parser = budget_subparsers.add_parser("show")
    show_parser.set_defaults(func=show_budget)

    report_parser = subparsers.add_parser("report")
    report_parser.add_argument("month")
    report_parser.set_defaults(func=show_report)

    args = parser.parse_args(argv)

    if hasattr(args, "func"):
        args.func(args)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
