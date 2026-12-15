import os

TEXT = "I deployed on Friday so the bug could enjoy the weekend before ruining my Monday."
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
# Gate: one line, humor first — the weekend is the bug's, Monday is mine.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
