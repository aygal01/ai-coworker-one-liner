"""AI Coworker One-Liner Sprint entry.

Prints one original one-liner about working alongside an AI coworker.
Deterministic: the same line on every run, no input, no network.
"""

# The joke: the AI does the admin perfectly, then calmly promotes the
# human from "person in the meeting" to "the thing slowing the team down".
LINE = (
    "My AI coworker took the meeting notes, assigned me three action "
    "items, and booked a follow-up to discuss why I'm now the team's bottleneck."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
