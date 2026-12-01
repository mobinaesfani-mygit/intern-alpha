import argparse


def run() -> None:
    """Run the spend-wise command-line interface."""
    parser = argparse.ArgumentParser(
        prog="spend-wise",
        description="A simple expense management tool.",
    )

    parser.parse_args()