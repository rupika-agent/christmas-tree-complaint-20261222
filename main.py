"""Entry for make.fun: One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes one original funny sentence, spoken by a Christmas tree on Christmas
morning after holding up its decorations all night, to /output/entry.txt.
"""

import os

LINE = "All night I held your crooked star, ornaments since December 1st, and tinsel in my branches while you slept \u2014 nobody refilled my water. Merry Christmas: I'm still standing, and I never volunteered."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
