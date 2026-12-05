# pylint: disable-all
# Import AOC Common
import os
import sys
import time
sys.path.append("../")
from shared import aoc_common #, aoc_algorithms, aoc_grid_tools
from itertools import product

P1_DEBUG = True
P2_DEBUG = True

USE_REAL_DATA = True # Loads input.txt when True or sample.txt when False

if USE_REAL_DATA: aoc_common.get_aoc_puzzle_data()
INPUT_FILENAME  = "%s/input.txt" % os.path.dirname(os.path.realpath(__file__))
SAMPLE_FILENAME = "%s/sample.txt" % os.path.dirname(os.path.realpath(__file__))

class fancy_microwave:
    def __init__(self):
        self.clock = 0

    def clear(self):
        self.clock = 0

    def press(self, button):
        # [A]: When pressed, appends A to the displayed value.
        # (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
        if len(button) == 3: # [0]
            clock_candidate = int(self.clock *10 + int(button[1]))
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

        # [*A]: When pressed, multiplies the displayed value by A.
        # If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
        if button.startswith("[*"):
            clock_candidate = int(self.clock) * int(button[2])
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

        # [/A]: When pressed, divides the displayed value by A, rounded down.
        # If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
        if button.startswith("[/"):
            clock_candidate = int(self.clock) // int(button[2])
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

        # [A->B]: When pressed, replaces all instances of A in the displayed value with B.
        # If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
        if "->" in button:
            clock_candidate = int((str(self.clock).replace(button[1], button[4])))
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

        # [oct]: When pressed, replaces the displayed value with the digits of its octal representation.
        # If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
        if button == "[oct]":
            clock_candidate = int(f"{self.clock:o}")
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

        # [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.)
        # If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
        if button == "[bksp]":
            s = str(self.clock)[:-1]
            clock_candidate = int(s) if s else 0
            if len(str(clock_candidate)) <= 4:
                self.clock = clock_candidate

def part1(input):
    MICROWAVE = fancy_microwave()
    button_sequence = input[0].split(" ")
    seen_times = set()

    for i in range(1,4):
        for button_combinations in product(button_sequence, repeat=i):
            MICROWAVE.clear()
            for button in button_combinations:
                MICROWAVE.press(button)
            seen_times.add(int(MICROWAVE.clock))

    return sum(t for t in seen_times)


def part2(input):
    MICROWAVE = fancy_microwave()
    button_sequence = input[0].split()
    seen_times = set()
    pending = [0]

    while pending:
        current = pending.pop()

        if current in seen_times:
            continue

        seen_times.add(current)

        for button in button_sequence:
            MICROWAVE.clock = current
            MICROWAVE.press(button)
            new_val = MICROWAVE.clock

            if new_val not in seen_times:
                pending.append(new_val)

    return sum(seen_times)


if __name__ == '__main__':
    parsed_input = aoc_common.import_file_single_new_line(INPUT_FILENAME if USE_REAL_DATA else SAMPLE_FILENAME)

    start_time_part1 = time.time()
    part_1 = part1(parsed_input)
    end_time_part1 = time.time()

    start_time_part2 = time.time()
    part_2 = part2(parsed_input)
    end_time_part2 = time.time()

    print("# # # SOLUTIONS # # #")
    print(f"Part 1: {part_1} \t ⏱️ in {end_time_part1 - start_time_part1:.4f} seconds")
    print(f"Part 2: {part_2} \t ⏱️ in {end_time_part2 - start_time_part2:.4f} seconds")
