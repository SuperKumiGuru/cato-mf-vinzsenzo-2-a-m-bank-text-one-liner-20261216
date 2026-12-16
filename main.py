#!/usr/bin/env python3
"""Write the competition entry to output/entry.txt."""
# A deadpan text-message entry: a bank notification about overdraft fraud-approval, written in account-to-owner voice.

import os


def main():
    out_dir = os.environ.get("MF_OUTPUT", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    msg = (
        "Good morning! Balance -$312.67 across 8 transactions between "
        "1 AM and 3 AM, all fraud-approved under our 'we're not looking into this' protocol. Have a great day."
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(msg)


if __name__ == "__main__":
    main()
