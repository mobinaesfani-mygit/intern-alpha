from pathlib import Path
import shutil


CATEGORIES = {"images": [".jpg", ".jpeg", ".png", ".gif"],"documents": [".pdf", ".txt", ".docx", ".csv"],"videos": [".mp4", ".mkv", ".mov"],"audio": [".mp3", ".wav"],"archives": [".zip", ".rar", ".7z"]}


def plan_moves(folder):
    folder = Path(folder)
    moves = []
    used_names = set()

    if not folder.is_dir():
        raise NotADirectoryError(folder)

    for file in sorted(folder.rglob("*")):
        if not file.is_file():
            continue

        relative_parts = file.relative_to(folder).parts
        if relative_parts[0] in list(CATEGORIES) + ["others"]:
            continue

        category = "others"

        for name, extensions in CATEGORIES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination = folder / category / file.name
        counter = 1

        while destination.exists() or destination in used_names:
            new_name = f"{file.stem}_{counter}{file.suffix}"
            destination = folder / category / new_name
            counter += 1

        used_names.add(destination)
        moves.append({"source": file,"destination": destination})
    return moves


def apply_moves(moves, dry_run=True):
    reports = []

    for move in moves:
        source = Path(move["source"])
        destination = Path(move["destination"])

        if dry_run:
            reports.append(f"DRY RUN: {source} -> {destination}")
            continue

        if not source.exists():
            continue

        if destination.exists():
            counter = 1

            while True:
                new_name = f"{destination.stem}_{counter}{destination.suffix}"
                new_path = destination.with_name(new_name)

                if not new_path.exists():
                    destination = new_path
                    break

                counter += 1

        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(destination))
        reports.append(f"MOVED: {source} -> {destination}")

    return reports