"""Write the one-line 3 a.m. refactor commit message for make.fun."""

from pathlib import Path

MESSAGE = (
    "refactor(auth): simplified login at 3 a.m. into one elegant function; "
    "it logs everyone in as admin now, which I'm proudly calling single sign-on."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()
