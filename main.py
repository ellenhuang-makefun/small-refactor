import os
from pathlib import Path

PARTS = []
PARTS.append("refactor: small cleanup, ")
PARTS.append("remove 'TODO: delete ")
PARTS.append("before launch' from ")
PARTS.append("214 files; ")
PARTS.append("we launched in 2019")


def entry_text():
    return "".join(PARTS) + "\n"


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
