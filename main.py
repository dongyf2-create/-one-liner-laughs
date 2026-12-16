"""One-Liner Laughs entry.

Writes a single funny one-liner to /output/entry.txt and prints it.
"""
import os

LINE = "Those three minutes of phone time before bed are the happiest five hours of my day."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
