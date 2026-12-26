import math

from study_ops.errors import InvalidCardError

KINDS = {"text", "number"}


def make_card(front, back, kind="text"):
    clean_front = " ".join(front.split())
    if not clean_front:
        raise InvalidCardError("front is empty")

    answers = [a.strip() for a in back.split("|") if a.strip()]
    if not answers:
        raise InvalidCardError("back is empty")

    clean_kind = kind.strip().lower()
    if clean_kind not in KINDS:
        raise InvalidCardError(f"unknown kind: {clean_kind}")

    if clean_kind == "number":
        for answer in answers:
            try:
                number = float(answer)
            except ValueError:
                raise InvalidCardError(f"not a number: {answer}") from None
            if not math.isfinite(number):
                raise InvalidCardError(f"not a finite number: {answer}")

    return {"front": clean_front, "answers": answers, "kind": clean_kind}
