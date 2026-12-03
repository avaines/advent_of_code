# pylint: disable-all
# Import AOC Common
import os
import sys
import time
sys.path.append("../")
from shared import aoc_common #, aoc_algorithms, aoc_grid_tools
from itertools import combinations

P1_DEBUG = False
P2_DEBUG = True

USE_REAL_DATA = True # Loads input.txt when True or sample.txt when False

if USE_REAL_DATA: aoc_common.get_aoc_puzzle_data()
INPUT_FILENAME  = "%s/input.txt" % os.path.dirname(os.path.realpath(__file__))
SAMPLE_FILENAME = "%s/sample1.txt" % os.path.dirname(os.path.realpath(__file__))


def part1(input):
    tree_squares = 0

    # for r, row in enumerate(input):
    #     # find all trees in this row
    #     trees_in_row = []
    #     for c, cell in enumerate(row):
    #         # if P1_DEBUG: print(f"Checking cell at ({r}, {c}): {cell}")
    #         if cell == "#":
    #             trees_in_row.append((r, c))

    #     # find each pair of trees in the row and figure out distance between them
    #     for tree1, tree2 in combinations(trees_in_row, 2):
    #         r1, c1 = tree1
    #         r2, c2 = tree2
    #         distance = abs(c2 - c1)
    #         if P1_DEBUG: print(f"Distance between trees at ({r1}, {c1}) and ({r2}, {c2}): {distance}")

    #         # check tree in the vertical column the same distance from tree1 and tree2, to find tree3, tree4 shold be in the opposite corners forming a rectangle, add rectangle to tree_squares
    #         if r1 + distance < len(input) and input[r1 + distance][c1] == "#" and input[r1 + distance][c2] == "#":
    #             if P1_DEBUG: print(f"Found vertical trees at ({r1 + distance}, {c1}) and ({r1 + distance}, {c2}) forming a rectangle with ({r1}, {c1}) and ({r2}, {c2})")
    #             tree_squares += 1

    # I did part two so badly I accidently wrote part 1 better
    for r, row in enumerate(input):
        for c, cell in enumerate(row):
            if cell == "#":
                for c2 in range(c + 1, len(row)):
                    if row[c2] == "#":
                        distance = c2 - c
                        if r + distance < len(input) and input[r + distance][c] == "#" and input[r + distance][c2] == "#":
                            tree_squares += 1


    if P1_DEBUG: print(f"Doing Part 1 things")
    return tree_squares


def part2(input):
    tree_squares = 0
    # find the first tree in the current row. the next tree cannot be on the same row and needs to be at an angle
    # so move over at least one column and down the rows to find the next tree, then check the opposite corners to form a rectangle, add to tree_squares
    # Find the top right corner of the rectangle, by knowing the top left and top right of a candidate bottom left and bottom right can be checked to confirm the rectangle exists
    for r, row in enumerate(input):
        for c, cell in enumerate(row):
            if cell == "#":
                # found the tree. now check down a row and over at least one column until we find all trees which could be the top right of the rotated square, add coords to a list of candidate top right corners
                candidate_top_right_corners = []
                for c2 in range(c + 1, len(row)):
                    for r2 in range(r + 1, len(input)):
                        if input[r2][c2] == "#":
                            candidate_top_right_corners.append((r2, c2))
                            if P2_DEBUG: print(f"Found candidate top right corner at ({r2}, {c2}) for tree at ({r}, {c})")


                # for each of the canidate top-right corners, check its distance from the current tree to find the potential bottom corners
                for r2, c2 in candidate_top_right_corners:
                    vertical_distance = r2 - r
                    horizontal_distance = c2 - c

                    bottom_left_row = r + horizontal_distance
                    bottom_left_col = c - vertical_distance
                    bottom_right_row = r2 + horizontal_distance
                    bottom_right_col = c2 - vertical_distance

                    if (bottom_right_row < len(input)
                        and 0 <= bottom_left_col < len(input[bottom_left_row])
                        and 0 <= bottom_right_col < len(input[bottom_right_row])
                        and input[bottom_left_row][bottom_left_col] == "#"
                        and input[bottom_right_row][bottom_right_col] == "#"):
                        tree_squares += 1
                        if P2_DEBUG: print(f"Found rotated square with top left at ({r}, {c}) and top right corner at ({r2}, {c2})")    

    return tree_squares


if __name__ == '__main__':
    parsed_input = aoc_common.import_file_as_grid(INPUT_FILENAME if USE_REAL_DATA else SAMPLE_FILENAME)

    start_time_part1 = time.time()
    part_1 = part1(parsed_input)
    end_time_part1 = time.time()

    start_time_part2 = time.time()
    part_2 = part2(parsed_input) + part_1
    end_time_part2 = time.time()

    print("# # # SOLUTIONS # # #")
    print(f"Part 1: {part_1} \t ⏱️ in {end_time_part1 - start_time_part1:.4f} seconds")
    print(f"Part 2: {part_2} \t ⏱️ in {end_time_part2 - start_time_part2:.4f} seconds")
