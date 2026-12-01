from typing import List

def read_day1(infile: str) -> List[int]:
    """ Read data fromm day1 and return as a list of numbers)"""
    nums = []
    with open(infile, "r") as f:
        line = f.readline().strip()
        while len(line) > 0:
            nums.append(int(line))
            line = f.readline().strip()
    return nums