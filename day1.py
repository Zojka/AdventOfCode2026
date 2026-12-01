from scripts.tools import read_day1
import argparse

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", type=bool, default=False, help="Toggle to run day1 part2")

    args = parser.parse_args()

    data = read_day1(args.input)

    counts = {}

    for i in data:
        if i in counts.keys():
            counts[i] += 1
        else:
            counts[i] = 1
    
    sorted_counts = list(dict(sorted(counts.items(), key=lambda item: item[1])).keys())
    
    if args.second_part: 
        first, second, third = sorted_counts[0], sorted_counts[1], sorted_counts[2]
        print(first * second * third)

    else: # perform first part of the task
        first, second, third = sorted_counts[-1], sorted_counts[-2], sorted_counts[-3]
        print(first * second * third)



if __name__ == "__main__":
    main()