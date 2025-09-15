import argparse
from .gui import run_gui
from . import text_game


def main():
    parser = argparse.ArgumentParser(prog="number-guess", description="Number Guessing Game")
    parser.add_argument(
        "--mode",
        choices=["gui", "text"],
        default="gui",
        help="Launch mode: GUI (default) or text",
    )
    args = parser.parse_args()

    if args.mode == "gui":
        run_gui()
    else:
        text_game.run()

