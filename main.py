"""Write the one-line alarm clock review entry to /output/entry.txt."""

import os

ENTRY = (
    "Five stars: it screams at 6:03, my cat now leaves at 6:02, "
    "and I get up only to keep his respect."
)


def main() -> None:
    # Guard the bounty gate (140) with margin, counting bytes as well as
    # characters, so a future edit can never silently ship an over-long line.
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 135, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= 135, len(ENTRY.encode("utf-8"))
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
