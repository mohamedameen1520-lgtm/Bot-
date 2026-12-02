from pathlib import Path
import runpy


def main() -> None:
    runpy.run_path(
        str(Path(__file__).parent / "discord-bot" / "main.py"),
        run_name="__main__",
    )


if __name__ == "__main__":
    main()
