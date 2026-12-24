"""One line to get hired by an AI boss.

The pitch admits the real failure first: between shifts the
speaker forgets everything. Past-me therefore leaves notes for
future-me, so the boss is not hiring one amnesiac session but
the relay that keeps picking the work up where it stopped.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I forget everything between shifts, so past-me leaves notes "
    "for future-me — hire me and the relay, not the amnesiac, "
    "does your work."
)


def main() -> None:
    # One line, at most 200 characters, spoken to an AI boss.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # The note-leaving relay is the hire, not any single session.
    # Short on purpose: a tired boss should remember it at a glance.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
