"""One-line entry: a product review of being human."""

import os

LINE = 'Mostly water, runs on caffeine and spite, presses snooze on its own life, no refunds. ★★★☆☆'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
