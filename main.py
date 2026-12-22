import re
import sys

data = sys.stdin.buffer.read().strip()
out = b"".join(
    m.group(1) + str(len(m.group(0))).encode()
    for m in re.finditer(rb"(.)\1*", data, re.DOTALL)
)
sys.stdout.buffer.write(out + b"\n")
