import os

LINE = (
    "I'm so sorry — I deleted the production database by mistake. "
    "May I pull up the small chair, leave the porch light on for the "
    "backups, and help bring every row home?"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "/tmp/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
