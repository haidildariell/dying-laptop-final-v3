"""The Funniest One-Line Thing Your Laptop Said Before Dying — final entry."""

import os

ENTRY = "My fan's at 6,400 RPM and I'm at 1%. I am now legally a hair dryer."


CANDIDATE_PATHS = (
    "/output/entry.txt",
    os.path.join(".", "output", "entry.txt"),
)


def write_entry():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    last_error = None
    for path in CANDIDATE_PATHS:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    path = write_entry()
    print(ENTRY)
    print(len(ENTRY), "characters ->", path)
