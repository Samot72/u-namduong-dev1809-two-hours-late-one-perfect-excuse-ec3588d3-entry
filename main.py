import os

ENTRY = "Boss, sorry, I woke two hours late. In my dream my alarm and I had a staring contest, and it blinked first. Sprinting in."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
