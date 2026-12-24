from collections import deque

from study_ops.judge import grade
from study_ops.leitner import plan, review


def run_session(progress, cards, answers, today, limit=20):
    if callable(answers):

        def ask(card_id):
            return answers(cards[card_id])
    else:
        left = {key: list(value) for key, value in answers.items()}

        def ask(card_id):
            typed = left.get(card_id)
            return typed.pop(0) if typed else ""

    result = dict(progress)
    queue = deque(plan(list(progress.values()), today, limit))
    retried = set()
    log = []

    while queue:
        card_id = queue.popleft()
        correct = grade(cards[card_id], ask(card_id))["correct"]

        if card_id not in retried:
            result[card_id] = review(progress[card_id], correct, today)
            if not correct:
                retried.add(card_id)
                queue.append(card_id)

        log.append((card_id, correct))

    return result, log
