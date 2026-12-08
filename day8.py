from scripts.tools import read_day8
import argparse
from math import ceil, isqrt


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-p", "--plot", action="store_true")
    parser.add_argument("-s", "--second_part", help="Toggle to run day6 part1", action="store_true")
    parser.add_argument("-e", "--example", help="True if using the example input", action="store_true")

    args = parser.parse_args()

    seed, start, length = read_day8(args.input)
    print(seed, start, length)

    counter = 1
    final_length = start + length 

    if args.second_part:
        start += 100000000000000
        seed_length = len(seed)
        password = ''

        for i in range(start, start+length):
            index = i

            while index > seed_length:
                step = get_step(index, seed_length)
                number = step * (step + 1) // 2 + seed_length
                index = find_previous(index, number, step)
            password += seed[index - 1]
            # print(i, index)

        print(password)
    else:
        counter = 1
        final_length = start + length

        while len(seed) < final_length:
            fragment = seed[counter - 1 :counter+counter - 1]
            seed += fragment[::-1]
            # print(f"Step {counter}\n{fragment}\n{seed}")
            counter += 1
            
        print(seed[start-1:start+length-1])
   

def find_previous(current, number, step):
    return step + number - current

def get_step(i, length):
    if i <= length:
        return 0

    n = i - length
    step = (isqrt(1 + 8 * n) - 1) // 2

    if step * (step + 1) // 2 < n:
        step += 1

    return step

if __name__ == "__main__":
    main()