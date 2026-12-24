"""Fast run-length decoder: letter+count pairs, expanded exactly.

No regex import -- loading it costs more than the decode.
Two bytes.translate tables blank out one side each, split()
hands back the letters and the counts in order, and a single
join of repeated letters builds the answer. Neighbouring
pairs with the same letter stay separate runs, as required.
Reads the only .in file in the input directory and writes
the matching .out file, decoded string plus one LF.
"""

import os

# Table A blanks every digit, leaving the letters.
BLANK_DIGITS = bytes.maketrans(b"0123456789", b" " * 10)
# Table B blanks every lowercase letter, leaving the counts.
BLANK_LETTERS = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b" " * 26
)


def decode(data: bytes) -> bytes:
    letters = data.translate(BLANK_DIGITS).split()
    counts = data.translate(BLANK_LETTERS).split()
    parts = [letter * int(count) for letter, count in zip(letters, counts)]
    parts.append(b"\n")
    return b"".join(parts)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as handle:
        handle.write(decode(data))


if __name__ == "__main__":
    main()
