# pylint: disable-all
# Import AOC Common
from collections import Counter
import os
import sys
import time
sys.path.append("../")
from shared import aoc_common #, aoc_algorithms, aoc_grid_tools


P1_DEBUG = True
P2_DEBUG = True

USE_REAL_DATA = True # Loads input.txt when True or sample.txt when False

if USE_REAL_DATA: aoc_common.get_aoc_puzzle_data()
INPUT_FILENAME  = "%s/input.txt" % os.path.dirname(os.path.realpath(__file__))
SAMPLE_FILENAME = "%s/sample.txt" % os.path.dirname(os.path.realpath(__file__))

waypoints = {"r":0,
             "o":1,
             "y":2,
             "g":3,
             "b":4,
             "v":5}

def part1(input):
    steps = 0
    cur_pos = 0

    for next_pos in input:
        dist = (waypoints[next_pos] - cur_pos) % len(waypoints)
        if dist == 0:
            steps += len(waypoints)
        else:
            cur_pos = waypoints[next_pos]
            steps += dist

    if P1_DEBUG: print(f"Doing Part 1 things")
    return steps


def part2(input):

   if P2_DEBUG: print(f"Doing Part 2 things")
   return steps



if __name__ == '__main__':
    parsed_input = aoc_common.import_file_single_new_line(INPUT_FILENAME if USE_REAL_DATA else SAMPLE_FILENAME)

    start_time_part1 = time.time()
    part_1 = part1(list(parsed_input[0]))
    end_time_part1 = time.time()

    start_time_part2 = time.time()
    part_2 = part2(parsed_input)
    end_time_part2 = time.time()

    print("# # # SOLUTIONS # # #")
    print(f"Part 1: {part_1} \t ⏱️ in {end_time_part1 - start_time_part1:.4f} seconds")
    print(f"Part 2: {part_2} \t ⏱️ in {end_time_part2 - start_time_part2:.4f} seconds")
