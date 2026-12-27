"""Entry for make.fun: Wi-Fi Drops at 99 Percent, The Router's..."""

import os

SENTENCE = (
    "At 99%, my Wi-Fi vanished and the router just blinked "
    "like it was applauding its own cliffhanger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
