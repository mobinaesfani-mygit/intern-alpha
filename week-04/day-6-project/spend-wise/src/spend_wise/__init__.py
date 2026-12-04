"""Spend-wise: expense management package."""

__version__ = "0.1.0"


def main() -> None:
    """Entry point for the spend-wise command."""
    from spend_wise.cli import run

    run()
