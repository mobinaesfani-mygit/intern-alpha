from study_ops.feedback import near_miss


def test_near_miss_finds_similar_answer():
    assert near_miss("comit", ["branch", "commit"]) == "commit"


def test_near_miss_ignores_short_input():
    assert near_miss("co", ["commit"]) is None


def test_near_miss_ignores_different_word():
    assert near_miss("merge", ["branch"]) is None
