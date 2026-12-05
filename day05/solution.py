from collections import deque
from collections.abc import Callable
from os import path


def number(n: int) -> Callable[[int], int]:
    return lambda input: input * 10 + n


def multiply(n: int) -> Callable[[int], int]:
    return lambda input: input * n


def divide(n: int) -> Callable[[int], int]:
    return lambda input: input // n


def switch_a_b(a: int, b: int) -> Callable[[int], int]:
    return lambda input: int(str(input).replace(str(a), str(b)))


def octal(input: int) -> int:
    return int(oct(input)[2:])


def backspace(input: int) -> int:
    return input // 10


class Solution:
    def __init__(self) -> None:
        with open(path.join(path.dirname(__file__), "input.txt"), "r") as input_file:
            buttons = [
                button.strip("[]") for button in input_file.read().strip().split()
            ]
            self.buttons: list[Callable[[int], int]] = []
            for button in buttons:
                if button == "bksp":
                    self.buttons.append(backspace)
                elif button == "oct":
                    self.buttons.append(octal)
                elif "->" in button:
                    self.buttons.append(
                        switch_a_b(*[int(n) for n in button.split("->")])
                    )
                elif "*" in button:
                    self.buttons.append(multiply(int(button.strip("*"))))
                elif "/" in button:
                    self.buttons.append(divide(int(button.strip("/"))))
                else:
                    self.buttons.append(number(int(button)))

    def find_reachable_numbers(
        self,
        max_button_presses: int | None = None,
        max_allowed_value: int | None = None,
    ) -> set[int]:
        possible_numbers = set()
        queue = deque([(0, 0)])

        while queue:
            (val, button_presses) = queue.popleft()
            if val in possible_numbers:
                continue

            if max_allowed_value is not None and val > max_allowed_value:
                continue

            if max_button_presses is not None and button_presses > max_button_presses:
                continue

            possible_numbers.add(val)
            for button_press in self.buttons:
                new_val = button_press(val)
                queue.append((new_val, button_presses + 1))

        return possible_numbers

    def solve_part_1(self) -> int:
        return sum(self.find_reachable_numbers(max_button_presses=3))

    def solve_part_2(self) -> int:
        return sum(self.find_reachable_numbers(max_allowed_value=9999))


if __name__ == "__main__":
    s = Solution()
    print(
        f"""
        Day 05:
        Part 1 Solution: {s.solve_part_1()}
        Part 2 Solution: {s.solve_part_2()}
        """
    )
