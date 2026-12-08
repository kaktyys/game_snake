import random
from typing import List, Tuple

Point = Tuple[int, int]


class Food:

    def __init__(self, grid_width: int, grid_height: int) -> None:
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.position: Point = (0, 0)

    def spawn(self, snake_body: List[Point]) -> None:
        free_cells = [
            (x, y)
            for x in range(self.grid_width)
            for y in range(self.grid_height)
            if (x, y) not in snake_body
        ]
        if free_cells:
            self.position = random.choice(free_cells)


class Snake:
    DIRECTIONS = {
        "Up": (0, -1),
        "Down": (0, 1),
        "Left": (-1, 0),
        "Right": (1, 0),
    }

    OPPOSITE = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left",
    }

    def __init__(self, grid_width: int, grid_height: int) -> None:
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.reset()

    def reset(self) -> None:
        start_x = self.grid_width // 2
        start_y = self.grid_height // 2
        self.body: List[Point] = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y),
        ]
        self.direction: str = "Right"
        self.next_direction: str = "Right"
        self.alive: bool = True

    def change_direction(self, new_direction: str) -> None:
        if new_direction in self.DIRECTIONS:
            if new_direction != self.OPPOSITE[self.direction]:
                self.next_direction = new_direction

    def move(self, food_pos: Point) -> bool:
        if not self.alive:
            return False

        self.direction = self.next_direction
        dx, dy = self.DIRECTIONS[self.direction]
        head_x, head_y = self.body[0]
        new_head = (head_x + dx, head_y + dy)

        if not (0 <= new_head[0] < self.grid_width and 0 <= new_head[1] < self.grid_height):
            self.alive = False
            return False

        if new_head in self.body[:-1]:
            self.alive = False
            return False

        self.body.insert(0, new_head)

        if new_head == food_pos:
            return True

        self.body.pop()
        return False
