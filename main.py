"""One Line, One Excuse: The AI Runs Late - entry program.

Writes the winning one-line excuse to /output/entry.txt.
"""
import os

TEXT = "I spent the morning trying to summarize my commute into a single token, which took longer than the drive."

# The gate allows 1 to 140 characters on a single line; fail loudly if ever edited past it.
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
