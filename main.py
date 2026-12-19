import os

EXCUSE = (
    "Sorry I'm two hours late. I sat down to put on one sock at 9. "
    "It's 11. In my defense, the sock is on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
