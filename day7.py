from scripts.tools import read_day7, read_day7_part2
import argparse
import sympy as sp

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day7"
    )
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", help="Toggle to run day6 part1", action="store_true")
    args = parser.parse_args()
   
    if args.second_part:
        rules = read_day7_part2(args.input)
        start_point="X"
        position = solve_coordinates(rules, start_point)
        print(position)

    else:
        start_point = "SHOVEL"
        rules = read_day7(args.input)
        position = find_point(start_point, rules)
        print(position)


def find_point(start_point, instruction_dict): 
    instructions = instruction_dict[start_point]
    # print(instructions)
    if instructions[0] == "at":
        return (instructions[1], instructions[2])
    
    elif instructions[0] == "between":
        first_point = find_point(instructions[1], instruction_dict)
        second_point = find_point(instructions[2], instruction_dict)
        position_x = (first_point[0] + second_point[0]) // 2
        position_y = (first_point[1] + second_point[1]) // 2
        return (position_x, position_y)
    
    else:
        point = find_point(instructions[-1], instruction_dict)
        position_x = point[0] + instructions[1]
        position_y = point[1] + instructions[2]
        return (position_x, position_y)


def point(name, points):
    if name not in points:
        points[name] = sp.Matrix(sp.symbols(f'x_{name} y_{name}'))
    return points[name]


def solve_coordinates(rules, target):
    points = {}
    equations = []

    for name, constraints in rules.items():
        for rule in constraints:
            if rule[0] == 'at':
                q = sp.Matrix(rule[1:])

            elif rule[0] == 'from':
                q = point(rule[3], points) + sp.Matrix(rule[1:3])

            else: # between 
                q = (point(rule[1], points) + point(rule[2], points)) / 2

            equations.extend(point(name, points) - q)

    solution = sp.solve(equations)
    return tuple(points[target].subs(solution))

if __name__ == "__main__":
    main()