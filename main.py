import os

LINE = (
    "★★☆☆☆ Eleven months of $14.99 meditation-app renewals he never opens, "
    "plus $63 of 2 a.m. candles to 'calm down' — "
    "I am not a wallet, I am his unpaid therapist."
)


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
