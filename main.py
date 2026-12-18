"""Cat out-of-office entry: delegates the hallway sprints, signs with a hairball."""

import os

ENTRY = "Out of office until Monday: all 3 a.m. hallway sprints are delegated to the houseplant, my hairball on your keyboard is the signed handover, and I will review urgent mail by sitting on it."
CAP = 200


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
