
CLASS_A = [
    "Ali@example.com",
    "sara@example.com",
    "Reza@example.com",
    "mina@example.com",
    "  Nima@example.com ",
    "ali@example.com",
    "parisa@example.com",
    "Amir@example.com",
]

CLASS_B = [
    "ali@example.com",
    "SARA@example.com",
    "Kian@example.com",
    "mina@example.com",
    "Nima@example.com",
    "  reza@example.com ",
    "Maryam@example.com",
]

CLASS_C = [
    "ALI@example.com",
    "sara@example.com",
    "mina@example.com",
    "Kian@example.com",
    "  Pouya@example.com ",
    "Maryam@example.com",
    "Sina@example.com",
]


def normalize(emails: list[str]) -> set[str]:
    """Normalize emails by removing spaces and converting to lowercase."""
    return {email.strip().lower() for email in emails if email.strip()}


def students_in_all_classes(
    a: set[str],
    b: set[str],
    c: set[str]
) -> set[str]:
    """Return students enrolled in all three classes."""
    return a & b & c


def students_in_only_one_class(
    a: set[str],
    b: set[str],
    c: set[str]
) -> dict[str, set[str]]:
    """Return students who belong to exactly one class, grouped by class."""
    return {
        "class_a": a - (b | c),
        "class_b": b - (a | c),
        "class_c": c - (a | b),
    }


def all_students(
    a: set[str],
    b: set[str],
    c: set[str]
) -> set[str]:
    """Return all unique students across the three classes."""
    return a | b | c


def jaccard_similarity(
    a: set[str],
    b: set[str]
) -> float:
    """Calculate Jaccard similarity between two classes."""
    union = a | b

    if not union:
        return 0.0

    return len(a & b) / len(union)


def pairwise_similarity(
    a: set[str],
    b: set[str],
    c: set[str]
) -> dict[str, float]:
    """Compare all three pairs of classes."""
    return {
        "A-B": jaccard_similarity(a, b),
        "A-C": jaccard_similarity(a, c),
        "B-C": jaccard_similarity(b, c),
    }


if __name__ == "__main__":

    
    a = normalize(CLASS_A)
    b = normalize(CLASS_B)
    c = normalize(CLASS_C)

    print("Students in all classes:")
    print(sorted(students_in_all_classes(a, b, c)))

    print("\nStudents in only one class:")
    for class_name, students in students_in_only_one_class(a, b, c).items():
        print(f"{class_name}: {sorted(students)}")

    print("\nAll unique students:")
    print(sorted(all_students(a, b, c)))

    print("\nJaccard Similarity:")
    for pair, score in pairwise_similarity(a, b, c).items():
        print(f"{pair}: {score:.2%}")