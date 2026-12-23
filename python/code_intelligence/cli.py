"""Command-line entry point: `code-intelligence`."""

from code_intelligence import __version__
from code_intelligence._native import engine_version

PROJECT_NAME = "AI Code Intelligence Engine"


def main() -> None:
    print(PROJECT_NAME)
    print(f"Python application version: {__version__}")
    print(f"Rust engine version:        {engine_version()}")


if __name__ == "__main__":
    main()
