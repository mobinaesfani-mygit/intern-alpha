import argparse


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="spend-wise",
        description="A personal expense tracker",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="spend-wise 0.1.0",
    )

    parser.parse_args(argv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
