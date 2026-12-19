import difflib

from study_ops.textnorm import normalize


def near_miss(given, answers, cutoff=0.8):
    typed = normalize(given)
    if len(typed) < 3:
        return None

    top, top_score = None, -1.0
    for answer in answers:
        score = difflib.SequenceMatcher(None, typed, normalize(answer)).ratio()
        if score > top_score:
            top, top_score = answer, score

    if top_score >= cutoff:
        return top
    return None
