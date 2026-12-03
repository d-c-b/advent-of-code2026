from os import path


class Solution:
    def __init__(self) -> None:
        with open(path.join(path.dirname(__file__), "input.txt"), "r") as input_file:
            grid = input_file.read().strip().splitlines()
            assert len(grid) == len(grid[0])
            self.GRID_SIZE = len(grid)
            self.tree_coords = set()
            for j, row in enumerate(grid):
                for i, char in enumerate(row):
                    if char == "#":
                        self.tree_coords.add((i, j))

    def count_squares(self, allow_rotated: bool = False) -> int:
        squares_count = 0
        for j in range(self.GRID_SIZE):
            for i in range(self.GRID_SIZE):
                if (i, j) not in self.tree_coords:
                    continue
                max_side_distance = max(self.GRID_SIZE - i, self.GRID_SIZE - j)
                for side_length in range(1, max_side_distance):
                    if allow_rotated:
                        vectors = [(side_length - x, x) for x in range(side_length)]
                    else:
                        vectors = [(side_length, 0)]

                    for d1, d2 in vectors:
                        square_corners = [
                            (i, j),
                            (i + d1, j + d2),
                            (i + d1 - d2, j + d1 + d2),
                            (i - d2, j + d1),
                        ]
                        if all(coord in self.tree_coords for coord in square_corners):
                            squares_count += 1

        return squares_count

    def solve_part_1(self) -> int:
        return self.count_squares()

    def solve_part_2(self) -> int:
        return self.count_squares(allow_rotated=True)


if __name__ == "__main__":
    s = Solution()
    print(
        f"""
        Day 03:
        Part 1 Solution: {s.solve_part_1()}
        Part 2 Solution: {s.solve_part_2()}
        """
    )
