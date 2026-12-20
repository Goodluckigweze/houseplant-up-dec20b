"""Keep the Pot: day 19, no longer leaning toward the window."""

import os

ENTRY = "Day 19, no water. I stopped leaning to the window. Dust the fake fern Sundays, apologise twice daily, then act surprised. Keep the pot for the next victim."
CAP = 160

assert ENTRY.isascii(), "entry must be plain ASCII"
assert len(ENTRY.encode("utf-8")) <= CAP, "entry exceeds byte cap"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(ENTRY)

print(len(ENTRY.encode("utf-8")))
