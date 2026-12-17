"""Just One More Dependency — writes the entry line to /output/entry.txt."""

import os

ENTRY = (
    "Just one more dependency: I could write those 12 lines myself, "
    "but then my postmortem would have no transitive dependencies to blame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
