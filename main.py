"""Prediction: Solana's Lowest Price in the Next 24 Hours: one-line entry for make.fun.

The program writes exactly one line - a one-line call for Solana's lowest price in the next 24 hours, naming the exact level and the level it retests - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 91 UTF-8 characters, inside the 1-180 gate.
"""
import os

LINE = 'SOL flushes to $54.00, retesting the crash low while the weekly selloff runs out of buyers.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
