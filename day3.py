from scripts.tools import read_day3
import argparse
import numpy as np


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", type=bool, default=False, help="Toggle to run day1 part2")

    args = parser.parse_args()
    
    tree_indices = read_day3(args.input)

    squares = set()

    if args.second_part:
        for i in tree_indices:
            for j in tree_indices:
                if i != j:
                    distance_x = j[0] - i[0]
                    distance_y = j[1] - i[1]
                    candidate1 = (i[0] - distance_y, i[1] + distance_x)
                    candidate2 = (j[0] - distance_y, j[1] + distance_x)
                    if candidate1 in tree_indices and candidate2 in tree_indices:
                        square = tuple(sorted([i, j, candidate1, candidate2]))
                        squares.add(square)
    else:
        for i in tree_indices:
            for j in tree_indices:
                if i != j and i[0] == j[0]:
                    distance = j[1] - i[1]
                    candidate1 = (i[0] + distance, i[1])
                    candidate2 = (j[0 ]+ distance, j[1])
                    if candidate1 in tree_indices and candidate2 in tree_indices:
                        square = tuple(sorted([i, j, candidate1, candidate2]))
                        squares.add(square)
    print(len(squares)) 

if __name__ == "__main__":
    main()