from scripts.tools import read_day4
import argparse
import numpy as np
import re

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", type=bool, default=False, help="Toggle to run day1 part2")

    args = parser.parse_args()
    
    barcodes = read_day4(args.input)

    print(barcodes)
    if args.second_part:
        barcode = "".join(barcodes)
        res = find_repeat(barcode)
        print(len(res))
    else:
        cost = 0
        for barcode in barcodes:
            res = find_repeat(barcode)
            cost += len(res)
        print(cost)


def find_repeat(barcode):
    for i in range(1, len(barcode) + 1):
        unit = []
        for j in range(i):
            chars = set(barcode[j::i]) - {'?'}
            if len(chars) > 1:
                break
            unit.append(next(iter(chars), '?'))
        else:
            return ''.join(unit)


if __name__ == "__main__":
    main()