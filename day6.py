from scripts.tools import read_day6
import argparse
import networkx as nx
import matplotlib.pyplot as plt

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advent of code 2026 - day1"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-p", "--plot", action="store_true")
    parser.add_argument("-s", "--second_part", help="Toggle to run day6 part1", action="store_true")
    parser.add_argument("-e", "--example", help="True if using the example input", action="store_true")

    args = parser.parse_args()

    nodes, edges = read_day6(args.input)

    # print(sorted(nodes))
    # print(edges)
    
    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from(edges)

    if args.second_part:
        
        if args.example: # example input
            position1 = (11, 20)
            position2 = (10, 22)
            position3 = (12, 20)
            searched = '7'

        else: # true input
            print('ok')
            position1 = (47, 30)
            position2 = (29, 59)
            position3 = (56, 35)
            searched = '2026'

        corners = [node for node, degree in G.degree() if degree == 2]
        a = corners[0]
        # find distances to all other nodes
        da = nx.single_source_shortest_path_length(G, a)
        # other closest corner is the adjecent corner
        b = min(corners[1:], key=lambda c: da[c])
        db = nx.single_source_shortest_path_length(G, b)

        length = da[b]

        pos = {}

        # calculate the coordinates
        for node in G.nodes:
            x = (da[node] - db[node] + length) // 2
            y = da[node] - x

            pos[node] = (x, y)
        
        if args.plot:
            nx.draw(G, pos=pos, node_size=5)
            plt.gca().set_aspect("equal")
            plt.show()

        # rotating the constructed grid
        for swap in [False, True]: # do we swap the axes?
            for swap_x in [1, -1]:
                for swap_y in [1, -1]:

                    new_pos = {}

                    for node, (x, y) in pos.items():
                        if swap:
                            x, y = y, x

                        new_pos[node] = (swap_x * x, swap_y * y)

                    # Calculate correct positions
                    dx = position1[0] - new_pos['1'][0]
                    dy = position1[1] - new_pos['1'][1]

                    # Shift coordinates
                    for node, (x, y) in new_pos.items():
                        new_pos[node] = (x + dx, y + dy)
                    print(searched)
                    # Verify orientation
                    if (new_pos['2'] == position2 and new_pos['3'] == position3):
                        print(new_pos[searched])

                
    
    else:
        print(nx.center(G))
        if args.plot:
            nx.draw(G, with_labels=True)
            plt.show()

if __name__ == "__main__":
    main()