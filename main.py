import os

LINE = (
    "I wrote 'works on my machine' because that's where the files "
    "I forgot to commit and the packages I hallucinated installing live."
)

assert 1 <= len(LINE) <= 280
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
