from scripts.tools import read_day9
import argparse
import numpy as np
import networkx as nx

COST = {"|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
        }
DIRECTIONS = [(0, -1), (0, 1), (-1, 0), (1, 0)]

CONNECTIONS = {
    "|": [2, 3],
    "-": [0, 1],
    "F": [1, 3],
    "7": [0, 3],
    "L": [1, 2],
    "J": [0, 2]
}

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day9"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-s", "--second_part", help="Toggle to run day6 part1", action="store_true")

    args = parser.parse_args()

    matr = read_day9(args.input)

    if args.second_part:
        new_matr = fill_matrix_part2(fill_matrix(matr))
    else:
        new_matr = fill_matrix(matr)
    # for row in new_matr:
    #     print("".join(row))
    # print("Unresolved tiles:", np.sum(new_matr == "."))

    # G = build_graph(new_matr)
    # print("Connected components:", nx.number_connected_components(G))
    # print("Incorrect degrees:", sum(d != 2 for _, d in G.degree()))
    print(calculate_print_time(new_matr))


def calculate_print_time(matr):
    cost = 0
    for symbol in COST.keys():
        positions = np.argwhere(matr == symbol)
        for row, col in positions:
            value = COST[symbol] * (1 + row + col * 1000)
            cost += value
    return cost

def fill_matrix(matr):

    nrows = len(matr)
    ncols = len(matr[0])
    while True:
        dots = np.argwhere(matr == '.')
        print(matr)
        for row,col in dots:
            paths = [None, None, None, None] # change to True if possible and False if not possible [left, right, top, bottom]
           
            if col == 0:
                paths[0] = False
            else:
                if matr[row, col - 1] in ["F", "-", "L"]:
                    paths[0] = True
                elif matr[row, col - 1] in ["#", "|", "J", "7"]:
                    paths[0] = False 
            
            if col + 1 >= ncols:
                paths[1] = False
            else:   
                if matr[row, col + 1] in ["-", "7", "J"]:
                    paths[1] = True
                elif matr[row, col + 1] in ["#", "F", "L", "|"]:
                    paths[1] = False

            if row == 0:
                paths[2] = False
            else:
                if matr[row - 1, col] in ["7", "F", "|"]:
                    paths[2] = True
                elif matr[row - 1, col] in ["J", "L", "-", "#"]:
                    paths[2] = False

            if row + 1 >= nrows:
                paths[3] = False
            else:
                if matr[row + 1, col] in ["|", "L", "J"]:
                    paths[3] = True
                elif matr[row + 1, col] in ["-", "7", "F", "#"]:
                    paths[3] = False
            
            if (paths[0] is True and paths[1] is True) or (paths[2] is False and paths[3] is False):
                matr[row, col] = "-"
            elif (paths[0] is False and paths[1] is False) or (paths[2] is True and paths[3] is True):
                matr[row, col] = "|"
            elif (paths[0] is True and paths[2] is True) or  (paths[1] is False and paths[3] is False):
                matr[row, col] = "J"
            elif (paths[0] is False and paths[2] is False) or (paths[1] is True and paths[3] is True):
                matr[row, col] = "F"
            elif (paths[1] is True and paths[2] is True) or (paths[0] is False and paths[3] is False):
                matr[row, col] = "L"
            elif (paths[0] is True and paths[3] is True) or (paths[1] is False and paths[2] is False):
                matr[row, col] = "7"


        new_dots = np.argwhere(matr == '.')
        if len(dots) == len(new_dots):
            break
    return matr

def fill_matrix_part2(matr):

    nrows, ncols = matr.shape

    while True:
        dots = np.argwhere(matr == ".")
        G = build_graph(matr)

        for row, col in dots:
            paths = [None, None, None, None]

            if col == 0:
                paths[0] = False
            else:
                if matr[row, col - 1] in ["F", "-", "L"]:
                    paths[0] = True
                elif matr[row, col - 1] in ["#", "|", "J", "7"]:
                    paths[0] = False 
            
            if col + 1 >= ncols:
                paths[1] = False
            else:   
                if matr[row, col + 1] in ["-", "7", "J"]:
                    paths[1] = True
                elif matr[row, col + 1] in ["#", "F", "L", "|"]:
                    paths[1] = False

            if row == 0:
                paths[2] = False
            else:
                if matr[row - 1, col] in ["7", "F", "|"]:
                    paths[2] = True
                elif matr[row - 1, col] in ["J", "L", "-", "#"]:
                    paths[2] = False

            if row + 1 >= nrows:
                paths[3] = False
            else:
                if matr[row + 1, col] in ["|", "L", "J"]:
                    paths[3] = True
                elif matr[row + 1, col] in ["-", "7", "F", "#"]:
                    paths[3] = False

            paths = prevent_loops(G, paths, row, col)

            if (paths[0] is True and paths[1] is True) or (paths[2] is False and paths[3] is False):
                matr[row, col] = "-"
            elif (paths[0] is False and paths[1] is False) or (paths[2] is True and paths[3] is True):
                matr[row, col] = "|"
            elif (paths[0] is True and paths[2] is True) or  (paths[1] is False and paths[3] is False):
                matr[row, col] = "J"
            elif (paths[0] is False and paths[2] is False) or (paths[1] is True and paths[3] is True):
                matr[row, col] = "F"
            elif (paths[1] is True and paths[2] is True) or (paths[0] is False and paths[3] is False):
                matr[row, col] = "L"
            elif (paths[0] is True and paths[3] is True) or (paths[1] is False and paths[2] is False):
                matr[row, col] = "7"

            # update graph if a tile is changed
            if matr[row, col] != ".":
                for i in CONNECTIONS[matr[row, col]]:
                    dr, dc = DIRECTIONS[i]
                    neighbor = (row + dr, col + dc)

                    if neighbor in G:
                        G.add_edge((row, col), neighbor)

        new_dots = np.argwhere(matr == ".")

        if len(dots) == len(new_dots):
            break

    return matr

def build_graph(matr):
    G = nx.Graph()

    for row, col in np.argwhere(matr != "#"):
        G.add_node((row, col))

    for row, col in np.argwhere(matr != "#"):
        symbol = matr[row, col]

        if symbol == ".":
            continue

        for i in CONNECTIONS[symbol]:
            dr, dc = DIRECTIONS[i]
            neighbor = (row + dr, col + dc)

            if neighbor in G:
                G.add_edge((row, col), neighbor)

    return G

def prevent_loops(G, paths, row, col):
    node = (row, col)
    component = nx.node_connected_component(G, node)

    # Allow loop closure if all tiles are connected
    if len(component) == G.number_of_nodes():
        return paths

    for i, (dr, dc) in enumerate(DIRECTIONS):
        neighbor = (row + dr, col + dc)

        if paths[i] is None and neighbor in component:
            paths[i] = False

    return paths

if __name__ == "__main__":
    main()