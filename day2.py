from scripts.tools import read_day2
import argparse
import numpy as np


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", type=bool, default=False, help="Toggle to run day1 part2")

    args = parser.parse_args()
    order = ["r", "o", "y", "g", "b", "v"]
    data = read_day2(args.input)
    order_dict = {k: v for v, k in enumerate(order)}
    distances = setup_distance_matr(order=order)
    first = 0
    trip = []
    
    if args.second_part:
        second_order = ["r", "v", "b", "g", "y", "o"]
        new_str = ""
        result = 0
        count = 0
        for i in second_order:
            if data.count(i) > 0:
                count += 1
            result += (6* data.count(i))
        print(result - count)
    
    else:
        for i in range(len(data)):
            second = order_dict[data[i]]
            step = distances[first][second]
            trip.append(step)
            first = second
        print(int(sum(trip)))
    

def setup_distance_matr(order = ["r", "o", "y", "g", "b", "v"]):
    """Return a matrix with distances between points"""
    matr = np.empty((len(order), len(order)))
    for i in range(len(order)):
        for j in range(len(order)):
            if i == j:
                matr[i][j] = len(order)
            elif i < j:
                matr[i][j] = j - i
            else:
                matr[i][j] = len(order) - abs(i-j)
    return matr


if __name__ == "__main__":
    main()