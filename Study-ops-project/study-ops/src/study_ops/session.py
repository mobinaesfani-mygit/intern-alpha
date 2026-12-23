from collections import deque

from study_ops.judge import grade
from study_ops.leitner import plan, review


def run_session(progress, cards, answers, today, limit=20):
    result = dict(progress)
    log = []
    seen = set()
    queue = deque(plan(list(progress.values()), today, limit))
    typed = {key: deque(values) for key, values in answers.items()}

    while queue:
        card_id = queue.popleft()
        left = typed.get(card_id)
        given = left.popleft() if left else ""

        correct = grade(cards[card_id], given)["correct"]
        log.append((card_id, correct))

        if card_id not in seen:
            seen.add(card_id)
            result[card_id] = review(result[card_id], correct, today)
            if not correct:
                queue.append(card_id)

    return result, log
