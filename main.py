"""One sentence: the text message that was never sent."""
import os

LINE = "I never sent it, but I still keep Dad's plain little voicemail saved - just 'call me back' - because some days that is the whole conversation."
assert "\n" not in LINE


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
