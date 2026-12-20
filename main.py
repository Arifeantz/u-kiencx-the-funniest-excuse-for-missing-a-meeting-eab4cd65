import os

# One sentence, twenty words: the reminder, the coffee, the betrayal.
EXCUSE = (
    "Sorry, I wrote DO NOT FORGET on my left hand, washed it off "
    "making coffee, and the coffee said nothing."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
