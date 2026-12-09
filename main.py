import os

ENTRY = "You've unlocked me 43 times today to check for messages from people sitting three feet away."


def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
