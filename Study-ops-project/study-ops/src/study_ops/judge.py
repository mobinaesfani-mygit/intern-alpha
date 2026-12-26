from study_ops.textnorm import check_number, same_answer, to_number


def grade(card, given, tolerance=0.0):
    if not given or not given.strip():
        return {"correct": False, "matched": None}

    for answer in card["answers"]:
        if card["kind"] == "number":
            expected = to_number(answer)
            if expected is None:
                expected = float(answer)
            ok = check_number(given, expected, tolerance)
        else:
            ok = same_answer(given, answer)

        if ok:
            return {"correct": True, "matched": answer}

    return {"correct": False, "matched": None}
