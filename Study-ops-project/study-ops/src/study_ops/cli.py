import argparse
from datetime import date

from study_ops.errors import StudyOpsError
from study_ops.files import append_card, read_deck_file
from study_ops.importer import import_deck
from study_ops.leitner import stats
from study_ops.progress import card_id, sync_deck
from study_ops.reports import due_forecast
from study_ops.session import run_session
from study_ops.stats import session_summary
from study_ops.storage import load_state, save_state


def build_parser():
    parser = argparse.ArgumentParser(prog="study-ops")
    parser.add_argument("--deck", default="decks/my-deck.csv")
    parser.add_argument("--state", default="state.json")
    parser.add_argument("--today", type=int, default=None)

    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("sync")
    review_cmd = commands.add_parser("review")
    review_cmd.add_argument("--limit", type=int, default=20)
    commands.add_parser("report")
    add_cmd = commands.add_parser("add")
    add_cmd.add_argument("front")
    add_cmd.add_argument("back")
    add_cmd.add_argument("--kind", default="text")
    return parser


def main(argv=None, ask=input, out=print):
    args = build_parser().parse_args(argv)
    today = date.today().toordinal() if args.today is None else args.today

    try:
        if args.command == "add":
            card = append_card(args.deck, args.front, args.back, args.kind)
            out(f"added: {card['front']}")
            return 0
        deck, errors = import_deck(read_deck_file(args.deck))
        progress, added = sync_deck(load_state(args.state), deck, today)

        if args.command == "sync":
            for line, reason in errors:
                out(f"line {line}: {reason}")
            out(f"added {len(added)} cards, {len(errors)} errors")

        elif args.command == "review":
            cards = {card_id(card): card for card in deck}
            active = {key: value for key, value in progress.items() if key in cards}

            def answer(card):
                return ask(card["front"] + " > ")

            updated, log = run_session(active, cards, answer, today, args.limit)
            progress.update(updated)

            summary = session_summary(log)
            out(
                f"asked {summary['asked']}, first try {summary['first_try']}, "
                f"recovered {summary['recovered']}, missed {summary['missed']}"
            )

        else:
            for box, count in stats(list(progress.values())).items():
                out(f"box {box}: {count}")
            forecast = due_forecast(progress, today)
            out("next 7 days: " + " ".join(str(n) for n in forecast))

        save_state(args.state, progress)
    except (StudyOpsError, OSError) as e:
        out(f"error: {e}")
        return 1

    return 0
