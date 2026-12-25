import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

letters = data.translate(None, b"0123456789\n")
counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
singles = (b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
           b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z")
out = b"".join([singles[c - 97] * int(n) for c, n in zip(letters, counts)]) + b"\n"

with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(out)
