import os

TEXT = "I can't come in today: I sneezed so hard my smartwatch detected a car crash and is currently notifying my emergency contacts."

assert 0 < len(TEXT) <= 160


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
