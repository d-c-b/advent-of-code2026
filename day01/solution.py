import math
from collections import defaultdict
from os import path


class Solution:
    def __init__(self) -> None:
        with open(path.join(path.dirname(__file__), "input.txt"), "r") as input_file:
            self.ids = [
                int(item_id) for item_id in input_file.read().strip().splitlines()
            ]
        counts: defaultdict[int, int] = defaultdict(int)
        for item_id in self.ids:
            counts[item_id] += 1

        self.sorted_id_counts = sorted(counts.items(), key=lambda x: x[1])

    def solve_part_1(self) -> int:
        return math.prod([item_id for (item_id, _) in self.sorted_id_counts[::-1][:3]])

    def solve_part_2(self) -> int:
        return math.prod([item_id for (item_id, _) in self.sorted_id_counts[:3]])


if __name__ == "__main__":
    s = Solution()
    print(
        f"""
        Day 01:
        Part 1 Solution: {s.solve_part_1()}
        Part 2 Solution: {s.solve_part_2()}
        """
    )
