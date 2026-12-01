"""Phone's last words at 1% battery.

A one-line comedy entry for the make.fun bounty
"Last Words at 1 Percent". The program writes the
phone's farewell to /output/entry.txt as UTF-8 text.
"""

ENTRY = "I've been at 1% for twenty minutes. Relax — I'm not dying, I'm just dramatic."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
