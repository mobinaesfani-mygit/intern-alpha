import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA = BASE_DIR / "data" / "expenses.csv"
OUTPUT = BASE_DIR / "summary.json"


def read_expenses():
    expenses = []

    with DATA.open("r", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            amount = int(row["amount"].replace(",", ""))

            expenses.append({"category": row["category"].strip(),"amount": amount,"note": row["note"].strip()})

    return expenses


def make_summary(expenses):
    total = 0
    by_category = {}
    longest_note = ""

    for item in expenses:
        category = item["category"]
        amount = item["amount"]
        note = item["note"]

        total += amount

        by_category[category] = (by_category.get(category, 0) + amount)

        if len(note) > len(longest_note):
            longest_note = note

    return {"total": total,"by_category": by_category,"longest_note": longest_note}


def save_summary(summary):
    with OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(summary,file,ensure_ascii=False,indent=4)


def main():
    expenses = read_expenses()
    summary = make_summary(expenses)
    save_summary(summary)

    print("Summary created.")


if __name__ == "__main__":main()