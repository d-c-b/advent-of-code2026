from collections import Counter
from os import path

PATTERN = "roygbv"
PATTERN_LENGTH = len(PATTERN)


class Solution:
    def __init__(self) -> None:
        with open(path.join(path.dirname(__file__), "input.txt"), "r") as input_file:
            self.program = input_file.read().strip()
        self.start_position = "r"

    def distance(self, from_point: str, to_point: str) -> int:
        dist = (PATTERN.index(to_point) - PATTERN.index(from_point)) % PATTERN_LENGTH
        return dist or PATTERN_LENGTH

    def solve_part_1(self) -> int:
        distance_travelled, current = 0, self.start_position
        for next_position in self.program:
            distance_travelled += self.distance(current, next_position)
            current = next_position

        return distance_travelled

    def solve_part_2(self) -> int:
        counts = Counter(self.program)
        max_distance = 0
        i, current = (
            PATTERN.index(self.start_position),
            self.start_position,
        )

        while counts:
            next_point = PATTERN[i % PATTERN_LENGTH]
            if next_point in counts:
                n = counts.pop(next_point)
                max_distance += (
                    self.distance(current, next_point) + (n - 1) * PATTERN_LENGTH
                )
                current = next_point
            i -= 1

        return max_distance


if __name__ == "__main__":
    s = Solution()
    print(
        f"""
        Day 02:
        Part 1 Solution: {s.solve_part_1()}
        Part 2 Solution: {s.solve_part_2()}
        """
    )
