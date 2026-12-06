"""On the writer's CV, Word underlines their own name in red and suggests 'Nobody'."""

import os


ENTRY = "Word underlined my own name in red on my CV, then suggested I meant 'Nobody'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as output:
        output.write(ENTRY)


if __name__ == "__main__":
    main()
