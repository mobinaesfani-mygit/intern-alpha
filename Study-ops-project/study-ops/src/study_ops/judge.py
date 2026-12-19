from study_ops.textnorm import check_number, same_answer, to_number


def grade(card, given, tolerance=0.0):
    if not given or not given.strip():
        return {"correct": False, "matched": None}

    for answer in card["answers"]:
        if card["kind"] == "number":
            ok = check_number(given, to_number(answer), tolerance)
        else:
            ok = same_answer(given, answer)

        if ok:
            return {"correct": True, "matched": answer}

    return {"correct": False, "matched": None}
