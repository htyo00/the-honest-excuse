import os

ENTRY = (
    "Sorry it's late. Tuesday was meetings about this deadline, Wednesday "
    "was recovering from Tuesday, and Thursday I did it just badly "
    "enough to redo properly today."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
