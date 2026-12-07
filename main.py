"""make.fun entry: The Worst Bug Report Ever Written.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-bryanphan-the-worst-bug-report-ever-written-1a5965f6
"""

# The report, in three short sentences:
# it broke, I did nothing, it knows.
FIRST = "It broke when I looked at it."
SECOND = "I did nothing."
THIRD = "It knows what it did."

LINE = f"{FIRST} {SECOND} {THIRD}"


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
