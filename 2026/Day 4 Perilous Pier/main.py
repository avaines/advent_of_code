# pylint: disable-all
# Import AOC Common
from ast import pattern
import os
import sys
import time
import itertools
sys.path.append("../")
from shared import aoc_common #, aoc_algorithms, aoc_grid_tools


P1_DEBUG = True
P2_DEBUG = True

USE_REAL_DATA = True # Loads input.txt when True or sample.txt when False

if USE_REAL_DATA: aoc_common.get_aoc_puzzle_data()
INPUT_FILENAME  = "%s/input.txt" % os.path.dirname(os.path.realpath(__file__))
SAMPLE_FILENAME = "%s/sample1.txt" % os.path.dirname(os.path.realpath(__file__))


def printer(message, desired_length: int = 8):
    message = 'x' if message == '' else message # that was mean
    message_chars = list(message)
    barcode = ""

    for i in range(desired_length):
        barcode += message_chars[i % len(message_chars)]

    # if P1_DEBUG: print(f"Partial code: {message}, Barcode: {barcode}")
    return barcode


def part1(input):
    total=0
    for barcode in input:
        known_chars = [(i, char) for i, char in enumerate(barcode) if char != '?']

        for x in range(1, len(barcode) + 1):
            instructions = {}

            for i, char in known_chars:
                pos = i % x

                if pos in instructions and instructions[pos] != char:
                    break

                instructions[pos] = char
            else:
                printed_string = printer("".join(list(instructions.values())), len(barcode))
                if P1_DEBUG: print(f"Instruction length {x} worked for partial code {barcode}, producing {printed_string}")
                total+=x
                break

    return total


def part2(input):
    if P2_DEBUG: print(f"Doing Part 2 things")
    return "part 2 answer"


if __name__ == '__main__':
    parsed_input = aoc_common.import_file_single_new_line(INPUT_FILENAME if USE_REAL_DATA else SAMPLE_FILENAME)

    start_time_part1 = time.time()
    part_1 = part1(parsed_input)
    end_time_part1 = time.time()

    start_time_part2 = time.time()
    joined_lines = ["".join(parsed_input)]
    part_2 = part1(joined_lines)
    end_time_part2 = time.time()

    print("# # # SOLUTIONS # # #")
    print(f"Part 1: {part_1} \t ⏱️ in {end_time_part1 - start_time_part1:.4f} seconds")
    print(f"Part 2: {part_2} \t ⏱️ in {end_time_part2 - start_time_part2:.4f} seconds")
