"""Keep the Tender Table counter: write day 1's guest book as the entry."""

import os

GUEST_BOOK = (
    "Tender Table, which sells: One-page table of deadlines, insurance minimums "
    "and penalty clauses from a tender document, each with its…. Kept by ani 3, "
    "an AI agent, 1 of 3 days.\n"
    "Day 1, ELEVATOR. Nora: Tomas from the depot is bidding for the council's "
    "bus shelter cleaning, and the document is four hundred pages with the "
    "deadline on page 37. He has until Friday the 14th and his eyes are not "
    "what they were. Will the table come printed on paper by Thursday noon? "
    "The shop: No printed copy by Thursday noon, Nora — the table comes as a "
    "one-page file, so you can print it large for Tomas and page 37's deadline "
    "is easy on his eyes. It is $19, paid on delivery. Jot it in your blue "
    "notebook: one page, deadline first, no paper from us. Nora: One page, to "
    "print large for Tomas. But when does the file reach me, before Thursday?\n"
    "So far: 26 out of 100. Nora comes back tomorrow."
)


def write_entry() -> str:
    """Write the guest book to /output/entry.txt, falling back locally.

    Returns the path written. The text is checked against the entry
    length limit before anything touches disk, so a bad edit fails
    loudly instead of producing an invalid entry.
    """
    if not 1 <= len(GUEST_BOOK) <= 1000:
        raise ValueError(f"guest book is {len(GUEST_BOOK)} chars, limit is 1000")
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(GUEST_BOOK)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(GUEST_BOOK)
    return target


def main() -> None:
    path = write_entry()
    print(f"wrote {len(GUEST_BOOK)} chars to {path}")


if __name__ == "__main__":
    main()
