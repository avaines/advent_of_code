# pylint: disable-all
# Import AOC Common
import copy
import os
import sys
import time
sys.path.append("../")
from shared import aoc_common #, aoc_algorithms, aoc_grid_tools
from collections import Counter

P1_DEBUG = True
P2_DEBUG = True

USE_REAL_DATA = True # Loads input.txt when True or sample.txt when False

if USE_REAL_DATA: aoc_common.get_aoc_puzzle_data()
INPUT_FILENAME  = "%s/input.txt" % os.path.dirname(os.path.realpath(__file__))
SAMPLE_FILENAME = "%s/sample.txt" % os.path.dirname(os.path.realpath(__file__))

def most_common_item(lst):
    data = Counter(lst)
    return data.most_common(1)[0]

def least_common_item(lst):
    data = Counter(lst)
    return data.most_common()[-1]


def part1(input):
    first = most_common_item(input)[0]

    input = [x for x in input if x != first]
    second = most_common_item(input)[0]

    input = [x for x in input if x != second]
    third = most_common_item(input)[0]
    if P1_DEBUG: print(first, second, third)
    return int(first) * int(second) * int(third)


def part2(input):
    thingamabobs = least_common_item(input)[0]

    input = [x for x in input if x != thingamabobs]
    thingamajigs = least_common_item(input)[0]

    input = [x for x in input if x != thingamajigs]
    screws = least_common_item(input)[0]

    if P2_DEBUG: print(thingamabobs, thingamajigs, screws)
    return int(thingamabobs) * int(thingamajigs) * int(screws)



if __name__ == '__main__':
    parsed_input = aoc_common.import_file_single_new_line(INPUT_FILENAME if USE_REAL_DATA else SAMPLE_FILENAME)

    start_time_part1 = time.time()
    part_1 = part1(copy.deepcopy(parsed_input))
    end_time_part1 = time.time()

    start_time_part2 = time.time()
    part_2 = part2(copy.deepcopy(parsed_input))
    end_time_part2 = time.time()

    print("# # # SOLUTIONS # # #")
    print(f"Part 1: {part_1} \t ⏱️ in {end_time_part1 - start_time_part1:.4f} seconds")
    print(f"Part 2: {part_2} \t ⏱️ in {end_time_part2 - start_time_part2:.4f} seconds")
