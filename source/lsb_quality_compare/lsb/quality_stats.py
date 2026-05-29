#!/usr/bin/env python3
import argparse
from PIL import Image
import math
import os

def compute_mse(img1, img2):
    pixels1 = list(img1.getdata())
    pixels2 = list(img2.getdata())
    total = 0
    count = 0
    for (r1, g1, b1), (r2, g2, b2) in zip(pixels1, pixels2):
        total += (r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2
        count += 3
    return total / count if count > 0 else 0

def compute_psnr(mse):
    if mse == 0:
        return float('inf')
    return 10 * math.log10((255 ** 2) / mse)

def main():
    parser = argparse.ArgumentParser(description="Compute MSE and PSNR between original and stego images.")
    parser.add_argument("--original", default="samples/original.png")
    parser.add_argument("--dir", default="samples")
    parser.add_argument("--out", default="findings/quality_stats.txt")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    orig = Image.open(args.original).convert("RGB")
    stego_files = sorted(
        f for f in os.listdir(args.dir)
        if f.startswith("stego_") and f.endswith(".png")
    )
    lines = ["QUALITY_STATS_REPORT", f"ORIGINAL={args.original}"]
    for fname in stego_files:
        path = os.path.join(args.dir, fname)
        stego = Image.open(path).convert("RGB")
        mse = compute_mse(orig, stego)
        psnr = compute_psnr(mse)
        lines.append(f"FILE={path} MSE={mse:.4f} PSNR={psnr:.2f}")
    lines.append("STATS_OK")
    with open(args.out, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    for line in lines:
        print(line)

if __name__ == "__main__":
    main()
