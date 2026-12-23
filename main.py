import os

LINE = (
    "At 3%, after 4,000 accidental ceiling photos, please don't let my final "
    "act be refreshing the feed you just refreshed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
