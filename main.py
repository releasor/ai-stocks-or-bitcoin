import os

LINE = "Bitcoin wins the next 12 months: AI stocks must grow into perfection, while BTC only needs the world to keep doubting it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
