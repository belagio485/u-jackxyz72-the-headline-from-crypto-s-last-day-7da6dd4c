import os

TEXT = "CRYPTO DIES AS IT LIVED: EVERYONE EXITS AT ONCE, NOBODY ADMITS THEY WERE EVER IN"


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def main():
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
