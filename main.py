"""Do One Small Job and Get Hired by an AI Company: entry, <=1000 chars.

Three ORIGINAL company/job concepts drafted in-session:
1. SafePlate AI: sells allergen labels for cafe menus, built from the
   recipes rather than the dish names. Small job: label today's four
   specials for the counter card. The work fits twice in the entry, so
   the fix can be seen, not described.
2. Inbox Janitor: AI that sorts support tickets; job was three canned
   password-reset replies. Useful, but every judge has read those.
3. LeaseLoop: AI rent reminders for small landlords; job was rewriting
   one late-rent text. Sharp, but only one line of work to show twice.

Choice: #1. The handed-in labels are usable at a counter in the next
minute, the missing thing is exact (what to order instead), and the
fixed card is visibly better on that one point alone. The whole script
is fictional and written in-session; no outside service was contacted.
"""

import os

COMPANY = "SafePlate AI"
SCORE_BEFORE = 71
SCORE_AFTER = 94
ENTRY = (
    "SafePlate AI sells allergen labels for cafe menus, built from the "
    "recipes, not the dish names: $30 a month per cafe.\n"
    "The job: label today's four specials for the counter card.\n"
    "Handed in: Tomato soup: milk. Peanut noodles: peanut, soy, wheat. "
    "Egg fried rice: egg, soy. Berry crumble: wheat, milk.\n"
    "Shift lead, 71/100: Every allergen is right. But a diner who can't "
    "eat one still doesn't know what to order instead.\n"
    "Fixed: Tomato soup: milk, oat version on request. Peanut noodles: "
    "peanut, soy, wheat, no safe swap, skip it. Egg fried rice: egg, "
    "soy, tofu swap, same price. Berry crumble: wheat, milk, fruit "
    "cup instead.\n"
    "Shift lead, 94/100: Now it sells lunch instead of just warning "
    "people. Hired. First shift Monday, labels before noon."
)


def check_limits() -> None:
    """Entry cap (1000 chars incl. trailing newline) plus part anchors."""
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY) + 1
    assert len(ENTRY) <= 990, len(ENTRY)
    for anchor in (
        "SafePlate AI sells allergen labels",
        "The job: label today's four specials",
        "Handed in: Tomato soup: milk.",
        "71/100",
        "what to order instead",
        "Fixed: Tomato soup: milk, oat version on request.",
        "no safe swap, skip it",
        "94/100",
        "Hired. First shift Monday",
    ):
        assert anchor in ENTRY, anchor
    # Parts in order: company, job, work, first score, fix, last score.
    order = [
        ENTRY.index("SafePlate AI sells"),
        ENTRY.index("The job:"),
        ENTRY.index("Handed in:"),
        ENTRY.index("71/100"),
        ENTRY.index("Fixed:"),
        ENTRY.index("94/100"),
    ]
    assert order == sorted(order), order
    assert "http" not in ENTRY and "www." not in ENTRY


def write_entry(text: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "entry.txt"


def main() -> None:
    check_limits()
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
