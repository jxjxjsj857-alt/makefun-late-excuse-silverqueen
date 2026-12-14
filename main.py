import os

LINE = "Sorry I'm late — my toddler hid one of my shoes, and finding the other one first felt like rewarding the crime."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
