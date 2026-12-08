import tkinter as tk
from src.snake_model import Food, Snake
from src.renderer import Renderer


class App:

    GRID_WIDTH = 25
    GRID_HEIGHT = 25
    CELL_SIZE = 24
    INITIAL_DELAY_MS = 140

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Змейка (Snake Game)")
        self.root.resizable(False, False)

        canvas_width = self.GRID_WIDTH * self.CELL_SIZE
        canvas_height = self.GRID_HEIGHT * self.CELL_SIZE
        self.canvas = tk.Canvas(
            self.root,
            width=canvas_width,
            height=canvas_height,
            bg=Renderer.BG_COLOR,
            highlightthickness=0,
        )
        self.canvas.pack()

        self.snake = Snake(self.GRID_WIDTH, self.GRID_HEIGHT)
        self.food = Food(self.GRID_WIDTH, self.GRID_HEIGHT)
        self.renderer = Renderer(self.canvas, self.CELL_SIZE)

        self.score = 0
        self.paused = False
        self.delay_ms = self.INITIAL_DELAY_MS

        self.food.spawn(self.snake.body)
        self.root.bind("<KeyPress>", self._on_key_press)

    def _on_key_press(self, event: tk.Event) -> None:
        key = event.keysym
        key_map = {
            "Up": "Up",
            "w": "Up",
            "W": "Up",
            "Down": "Down",
            "s": "Down",
            "S": "Down",
            "Left": "Left",
            "a": "Left",
            "A": "Left",
            "Right": "Right",
            "d": "Right",
            "D": "Right",
        }

        if key in key_map and not self.paused:
            self.snake.change_direction(key_map[key])
        elif key == "space":
            if self.snake.alive:
                self.paused = not self.paused
        elif key in ("r", "R"):
            self.restart()

    def restart(self) -> None:
        self.snake.reset()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.paused = False
        self.delay_ms = self.INITIAL_DELAY_MS

    def _game_loop(self) -> None:
        if self.snake.alive and not self.paused:
            ate_food = self.snake.move(self.food.position)
            if ate_food:
                self.score += 10
                self.food.spawn(self.snake.body)
                self.delay_ms = max(60, self.INITIAL_DELAY_MS - self.score // 2)

        self.renderer.render(self.snake, self.food, self.score, self.paused)
        self.root.after(self.delay_ms, self._game_loop)

    def run(self) -> None:
        self._game_loop()
        self.root.mainloop()
