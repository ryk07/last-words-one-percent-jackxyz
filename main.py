"""Last Words at One Percent — entry program.

Writes the single dying line of a phone battery at 1% to
/output/entry.txt. Stdlib only; paths resolved from this file.
"""

import os

LINE = "One percent left, and I spent it keeping your 47 open tabs alive. Tell the charger it finally won."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
