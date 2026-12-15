import os

# One-line entry: a note stuck on the bathroom mirror for the morning.
# Revised after a local run: warm first, then a tiny morning routine.
LINE = "You look tired because you are loved, needed, and up too late - brush, splash, coffee, you've got this."
assert 1 <= len(LINE) <= 140

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
