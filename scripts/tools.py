from typing import List, Tuple
import numpy as np

def read_day1(infile: str) -> List[int]:
    """ Read data fromm day1 and return as a list of numbers)"""
    nums = []
    with open(infile, "r") as f:
        line = f.readline().strip()
        while len(line) > 0:
            nums.append(int(line))
            line = f.readline().strip()
    return nums

def read_day2(infile: str) -> str:
    """Load data as a simple string"""
    with open(infile, 'r') as f:
        data = f.read().strip()
    return data

def read_day3(infile: str) -> List[Tuple]:
    """Load tree indices"""
    with open(infile, 'r') as f:
        tree_indices = []
        i = 0
        line = f.readline().strip()
        while len(line) > 0:
            indices = [(i, j) for j, x in enumerate(line) if x == "#"]
            tree_indices += indices
            line = f.readline().strip()
            i += 1
    return tree_indices

def read_day4(infile: str) -> List[str]:
    """Load day4 input and return as list of strings"""
    with open(infile, 'r') as f:
        barcodes = f.read().splitlines()
    return barcodes

def read_day5(infile: str) -> set:
    """Load day5 buttons and return list of instructions"""

    with open(infile, "r") as f:
        inbut = f.readline().strip().split()
        new_buttons = []
        for i in range(len(inbut)):
            if len(inbut[i]) > 0:
                new_but = inbut[i][1:-1]
                new_buttons.append(new_but)
        return new_buttons

def read_day6(infile: str) -> dict:
    """Read connections into a dict"""

    edges = []
    nodes = []
    with open(infile, 'r') as f:
        line = f.readline().strip().split("-")
        while len(line[0]) > 0:
            connections = line[1].split(",")
            for i in connections:
                if (line[0], i) not in edges and ([i], line[0]) not in edges:
                    edges.append((line[0], i))
                if line[0] not in nodes:
                    nodes.append(line[0])
                if i not in nodes:
                    nodes.append(i)
            line = f.readline().strip().split("-")
    return nodes, edges

def read_day7(infile: str) -> dict:
    """read instructions to a dict"""
    instruction_dict = {}
    with open(infile, 'r') as f:
        line = f.readline().strip().split()
        while len(line) > 0:
            if line[2] == "at": # direct position
                instruction_dict[line[0]] = ("at", int(line[-1].split(",")[0]), int(line[-1].split(",")[1]))
            elif line[-2] == "from": # tuple ("from", x_dir, y_dir, start_point)
                instruction_dict[line[0]] = ("from", int(line[2].split(",")[0]), int(line[2].split(",")[1]), line[-1])
            else: # between 
                instruction_dict[line[0]] = ("between", line[3], line[5])
            line = f.readline().strip().split()
    return instruction_dict

def read_day7_part2(infile: str) -> dict:
    """read instructions to a dict, one point can have multiple instructions"""
    instruction_dict = {}
    with open(infile, 'r') as f:
        line = f.readline().strip().split()
        while len(line) > 0:
            if line[2] == "at": # direct position
                if line[0] in instruction_dict.keys():
                    instruction_dict[line[0]].append(("at", int(line[-1].split(",")[0]), int(line[-1].split(",")[1])))
                else:
                    instruction_dict[line[0]] = [("at", int(line[-1].split(",")[0]), int(line[-1].split(",")[1]))]
            
            elif line[-2] == "from": # tuple ("from", x_dir, y_dir, start_point)
                if line[0] in instruction_dict.keys():
                    instruction_dict[line[0]].append(("from", int(line[2].split(",")[0]), int(line[2].split(",")[1]), line[-1]))
                else:

                    instruction_dict[line[0]] = [("from", int(line[2].split(",")[0]), int(line[2].split(",")[1]), line[-1])]
            
            else: # between 
                if line[0] in instruction_dict.keys():
                    instruction_dict[line[0]].append(("between", line[3], line[5]))
                else:
                    instruction_dict[line[0]] = [("between", line[3], line[5])]
            line = f.readline().strip().split()
    return instruction_dict


def read_day8(infile: str) -> tuple:

    with open(infile, 'r') as f:
        lines = f.readlines()
        seed = lines[0].strip().split()[-1]
        start = int(lines[1].strip().split()[-1])
        length = int(lines[2].strip().split()[-1])
    return seed, start, length


def read_day9(infile: str):
    """Return a numpy matrix"""
    with open(infile, 'r') as f:
        matrix = np.array([list(line.strip()) for line in f])
    return matrix