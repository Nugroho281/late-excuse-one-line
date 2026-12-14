import os

LINE = "Sorry I'm late, my cat sat on my keys for 40 minutes, and I respect the chain of command."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
