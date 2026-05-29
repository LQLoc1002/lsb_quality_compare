#!/usr/bin/env python3
import os
import sys

expected = "stego_1bit.png"
path = "best_quality.txt"

if not os.path.exists(path):
    print("BEST_FAIL")
    print("missing best_quality.txt")
    sys.exit(1)

with open(path, "r", encoding="utf-8", errors="ignore") as f:
    value = f.read().strip()

print(f"BEST={value}")

if value == expected or value == "samples/stego_1bit.png":
    print("BEST_OK")
else:
    print("BEST_FAIL")
