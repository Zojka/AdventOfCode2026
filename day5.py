from scripts.tools import read_day5
import argparse
import numpy as np
import re
from math import floor
from itertools import product

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", type=bool, default=False, help="Toggle to run day1 part2")

    args = parser.parse_args()
    
    buttons = read_day5(args.input)

    if args.second_part:
        second_part(buttons)
    else:
        combos = list(product(buttons, repeat=3)) + list(product(buttons, repeat=1)) + list(product(buttons,repeat=2))
        
        result_list = set()
        for combo in combos:
            result = 0
            for action in combo:
                result = perform_action(action, result)
            result_list.add(result)
        print(sum(result_list))

def perform_action(instructions, old_number):
    
    if instructions.startswith("*"):
        numb = int(instructions[1:])
        new_number = old_number * numb
    
    elif instructions.startswith("/"):
        numb = int(instructions[1:])
        new_number = floor(old_number / numb)

    elif "->" in instructions:
        numbs = instructions.split("->")
        new_number = int(str(old_number).replace(numbs[0], numbs[1]))
    elif instructions == "oct":
        new_number = int(oct(old_number)[2:])
    elif instructions == "bksp":
        temp_number = str(old_number)
        if len(temp_number) == 1:
            new_number = 0
        else:
            new_number = int(temp_number[:-1])
    else:
        if old_number == 0:
            new_number = int(instructions)
        else:
            new_number = int(str(old_number) + instructions)
    return new_number

def perform_action_part2(instructions, old_number):
    
    if instructions.startswith("*"):
        numb = int(instructions[1:])
        new_number = old_number * numb
    
    elif instructions.startswith("/"):
        numb = int(instructions[1:])
        new_number = floor(old_number / numb)

    elif "->" in instructions:
        numbs = instructions.split("->")
        new_number = int(str(old_number).replace(numbs[0], numbs[1]))
    elif instructions == "oct":
        new_number = int(oct(old_number)[2:])
    elif instructions == "bksp":
        temp_number = str(old_number)
        if len(temp_number) == 1:
            new_number = 0
        else:
            new_number = int(temp_number[:-1])
    else:
        if old_number == 0:
            new_number = int(instructions)
        else:
            new_number = int(str(old_number) + instructions)
    
    if len(str(new_number)) > 4:
            return old_number
    return new_number

def second_part(buttons):
    result = set()
    result.add(0)

    new_result = perform_step(buttons, result)
    while len(result) != len(new_result):
        result = new_result
        new_result = perform_step(buttons, result)
    print(sum(new_result))

def perform_step(buttons, result):
    new_result = result.copy()
    for res in result:
        for button in buttons:
            new_result.add(perform_action_part2(button, res))
    return new_result

if __name__ == "__main__":
    main()