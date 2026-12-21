import os

LINE = "I didn't knock it over; it was loitering on the edge, staring at me, so I issued a gravity verdict - and it failed spectacularly. You're welcome."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
