from pathlib import Path


class FindSquare:
    """Count squares whose four corners are marked with #."""

    def __init__(self, filename):
        script_dir = Path(__file__).resolve().parent
        input_path = script_dir / filename
        self.grid = input_path.read_text(encoding="utf-8").splitlines()
        self.current_cursor = (0, 0)
        self.count = 0

    def find_right(self, start_col):
        """Find the first # at or after start_col in the cursor's row."""
        row, _ = self.current_cursor
        col = self.grid[row].find("#", start_col)
        return col if col != -1 else None

    def find_down(self, col, start_row):
        """Find the first # at or below start_row in column col."""
        for row in range(start_row, len(self.grid)):
            if col < len(self.grid[row]) and self.grid[row][col] == "#":
                return row
        return None

    def find_left(self, row):
        """Check for a # directly below the cursor (the top-left corner)."""
        _, col = self.current_cursor
        return col < len(self.grid[row]) and self.grid[row][col] == "#"

    def count_squares(self):
        self.count = 0
        for top_row, line in enumerate(self.grid):
            for left_col, mark in enumerate(line):
                self.current_cursor = (top_row, left_col)
                if mark != "#":
                    continue

                right_col = self.find_right(left_col + 1)
                while right_col is not None:
                    side = right_col - left_col
                    target_row = top_row + side

                    bottom_row = self.find_down(right_col, top_row + 1)
                    while bottom_row is not None and bottom_row < target_row:
                        bottom_row = self.find_down(right_col, bottom_row + 1)

                    if bottom_row == target_row and self.find_left(bottom_row):
                        self.count += 1

                    right_col = self.find_right(right_col + 1)

        return self.count


if __name__ == "__main__":
    filename = "D3_input.txt"
    print(FindSquare(filename).count_squares())
