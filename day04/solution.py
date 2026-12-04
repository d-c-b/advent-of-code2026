from os import path


class Solution:
    def __init__(self) -> None:
        with open(path.join(path.dirname(__file__), "input.txt"), "r") as input_file:
            self.barcodes = input_file.read().strip().splitlines()

    def check_valid_instructions_length(
        self, barcode: str, total_instructions: int
    ) -> bool:
        is_valid = True
        for instruction_number in range(total_instructions):
            if len(set(barcode[instruction_number::total_instructions]) - {"?"}) > 1:
                is_valid = False
                break

        return is_valid

    def find_min_instructions(self, barcode: str) -> int:
        min_instruction_length = 1
        while min_instruction_length < len(barcode):
            if self.check_valid_instructions_length(barcode, min_instruction_length):
                break
            min_instruction_length += 1

        return min_instruction_length

    def solve_part_1(self) -> int:
        return sum(self.find_min_instructions(barcode) for barcode in self.barcodes)

    def solve_part_2(self) -> int:
        return self.find_min_instructions("".join(self.barcodes))


if __name__ == "__main__":
    s = Solution()
    print(
        f"""
        Day 04:
        Part 1 Solution: {s.solve_part_1()}
        Part 2 Solution: {s.solve_part_2()}
        """
    )
