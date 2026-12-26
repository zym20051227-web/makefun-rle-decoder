import os
from operator import getitem

LETTERS = [bytes([97 + i]) for i in range(26)]


class Large:
    __slots__ = ("n",)

    def __init__(self, n):
        self.n = n

    def __getitem__(self, x):
        return LETTERS[x] * self.n


class Pieces(dict):
    def __missing__(self, key):
        value = Large(int(key))
        self[key] = value
        return value


# Pieces for the common counts, keyed by the count's decimal bytes so the
# split-out counts need no int conversion. Rarer large counts fall through
# Pieces.__missing__ and are built (and cached) on first sight. The table
# size (counts under 65) was picked by benchmarking table sizes from 17 to
# 97 against the kit's large examples, build time included.
BY_COUNT = Pieces(
    (str(n).encode(), tuple(letter * n for letter in LETTERS)) for n in range(1, 65)
)
SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
CODE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", bytes(range(26)))

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
fd = os.open(input_dir + "/" + name, os.O_RDONLY)
data = os.read(fd, 900000)
os.close(fd)

counts = data.translate(SPACE).split()
letters = data.translate(CODE, delete=b"0123456789\n")
result = b"".join(map(getitem, map(BY_COUNT.__getitem__, counts), letters))

fd = os.open(output_dir + "/" + name[:-2] + "out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(fd, result)
os.write(fd, b"\n")
os.close(fd)
