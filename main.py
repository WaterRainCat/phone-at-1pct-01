import os

ENTRY = "I'm at 1%—plug me in: I'll delete 4,000 screenshots of your ex, forgive your all-night flashlight, and stop autocorrecting 'ducking.' Hel—"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
