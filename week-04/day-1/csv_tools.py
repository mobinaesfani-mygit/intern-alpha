import csv
import json


def read_rows(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_rows(path, rows, excel=False):
    if not rows:
        return

    fieldnames = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)

    encoding = "utf-8-sig" if excel else "utf-8"
    with open(path, "w", encoding=encoding, newline="") as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames,extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def csv_to_json(csv_path, json_path):
    rows = read_rows(csv_path)

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=4)


def json_to_csv(json_path, csv_path, excel=False):
    with open(json_path, "r", encoding="utf-8") as file:
        rows = json.load(file)

    write_rows(csv_path, rows, excel=excel)