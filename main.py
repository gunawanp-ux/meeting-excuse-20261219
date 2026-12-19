import os

TEXT = (
    "Sorry - my calendar whispered the reminder so gently I mistook "
    "an important meeting for optional self-care."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
