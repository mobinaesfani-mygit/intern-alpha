from enrollment import (
    normalize,
    students_in_all_classes,
    students_in_only_one_class,
    all_students,
    jaccard_similarity,
    pairwise_similarity,
)


def test_normalize_basic():
    assert normalize([" Ali@Example.com ", "SARA@example.com"]) == {
        "ali@example.com",
        "sara@example.com",
    }


def test_normalize_duplicates():
    assert normalize(["ali@example.com", "ALI@example.com"]) == {
        "ali@example.com"
    }


def test_normalize_empty():
    assert normalize([]) == set()


def test_students_in_all_classes():
    a = {"ali", "sara", "reza"}
    b = {"ali", "sara", "mina"}
    c = {"ali", "sara", "kian"}

    assert students_in_all_classes(a, b, c) == {"ali", "sara"}


def test_students_in_only_one_class():
    a = {"ali", "sara", "reza"}
    b = {"ali", "mina"}
    c = {"ali", "kian"}

    assert students_in_only_one_class(a, b, c) == {
        "class_a": {"sara", "reza"},
        "class_b": {"mina"},
        "class_c": {"kian"},
    }


def test_all_students():
    a = {"ali", "sara"}
    b = {"sara", "mina"}
    c = {"mina", "kian"}

    assert all_students(a, b, c) == {
        "ali", "sara", "mina", "kian"
    }


def test_jaccard_similarity():
    a = {"ali", "sara", "reza"}
    b = {"ali", "sara", "mina"}

    assert jaccard_similarity(a, b) == 0.5


def test_jaccard_similarity_empty():
    assert jaccard_similarity(set(), set()) == 0.0


def test_pairwise_similarity():
    a = {"ali", "sara"}
    b = {"ali", "mina"}
    c = {"sara", "kian"}

    result = pairwise_similarity(a, b, c)

    assert result == {
        "A-B": 1 / 3,
        "A-C": 1 / 3,
        "B-C": 0.0,
    }