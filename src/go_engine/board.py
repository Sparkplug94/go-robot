from dataclasses import dataclass, field
from typing import Literal

COLUMNS = "ABCDEFGHJKLMNOPQRSTUVWXYZ"  # Go coordinates skip I.
type Color = Literal["B", "W"]
type Point = Literal["B", "W", ".", "?"]
type Move = tuple[Color, str]  # ("B", "E5") or ("W", "pass")


@dataclass
class Board:
    """A position in image order, with optional game information supplied separately."""

    size: int = 9
    to_play: Color | None = None
    history: list[Move] | None = None
    grid: list[list[Point]] = field(init=False)

    def __post_init__(self):
        """Create independent rows, starting at the top of the board."""
        if not 1 <= self.size <= len(COLUMNS):
            raise ValueError(f"Board size must be between 1 and {len(COLUMNS)}")
        self.grid = [["."] * self.size for _ in range(self.size)]

    def __str__(self) -> str:
        """Format the position and any recorded moves for print(board)."""
        player = {"B": "Black", "W": "White", None: "unknown"}[self.to_play]
        lines = [f"Go  {self.size}×{self.size}    To play: {player}", ""]
        columns = "   " + " ".join(COLUMNS[:self.size])
        lines.append(columns)
        for row, points in enumerate(self.grid):
            number = self.size - row
            lines.append(f"{number:2} {' '.join(points)} {number:2}")
        lines.extend([columns, "", "B black   W white   . empty   ? unknown", ""])

        if self.history is None:
            lines.append("History: unavailable")
        elif not self.history:
            lines.append("History: no moves yet")
        else:
            lines.append("History")
            for number, (color, move) in enumerate(self.history, start=1):
                lines.append(f"{number:3}. {color} {move}")
        return "\n".join(lines)
