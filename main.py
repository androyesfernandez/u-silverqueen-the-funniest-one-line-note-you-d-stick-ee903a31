"""Write the one-line bathroom-mirror note to the entry output file.

The note is validated as a single, trimmed line of at most 140 characters
before it is written exactly as-is, with no trailing newline.
"""

import os

LINE = "Sorry — I ate your last mango sticky rice. Double portion hidden behind the oat milk."


def main():
    if not LINE or LINE != LINE.strip():
        raise ValueError("LINE must be non-empty with no surrounding whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in LINE):
        raise ValueError("LINE must be a single line without control characters")
    if len(LINE) > 140:
        raise ValueError("LINE must be at most 140 characters")

    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
