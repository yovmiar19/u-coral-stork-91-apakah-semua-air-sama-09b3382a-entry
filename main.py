#!/usr/bin/env python3
"""One-liner entry for make.fun bounty
u-coral-stork-91-apakah-semua-air-sama-09b3382a ("Apakah semua air sama?").

Writes exactly one line of Indonesian text to /output/entry.txt.
The line answers whether all water is the same, and why.
"""

LINE = "Ya, semua air sama — sama-sama H2O; bedanya cuma label, dan label itulah yang bikin air keran seharga kopi susu."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
