"""The Dinner Table Argument Line.

Writes one plain-text sentence - a single unpopular food opinion - to
entry.txt. Deterministic: the same line on every run, stdlib only.
"""

import os

LINE = (
    "Mashed potatoes are just a vehicle for butter, and the turkey is "
    "only there so the gravy has something to apologize for."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
