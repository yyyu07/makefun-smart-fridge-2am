import os

TEXT = "2:07 a.m. family update: fourth opening tonight—the leftover cake is now pretending to be asleep."

print(TEXT, end="")

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except Exception:
    pass
