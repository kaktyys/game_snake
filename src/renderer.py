import tkinter as tk
from src.snake_model import Food, Snake


class Renderer:
    BG_COLOR = "#333333"
    SNAKE_HEAD_COLOR = "#FFFFFF"
    SNAKE_BODY_COLOR = "#CCCCCC"
    FOOD_COLOR = "#FF0066"
    TEXT_COLOR = "#FFFFFF"

    def __init__(self, canvas: tk.Canvas, cell_size: int) -> None:
        self.canvas = canvas
        self.cell_size = cell_size

    def render(self, snake: Snake, food: Food, score: int, paused: bool) -> None:
        self.canvas.delete("all")

        fx, fy = food.position
        self._draw_cell(fx, fy, self.FOOD_COLOR)

        for index, (sx, sy) in enumerate(snake.body):
            color = self.SNAKE_HEAD_COLOR if index == 0 else self.SNAKE_BODY_COLOR
            self._draw_cell(sx, sy, color)

        self.canvas.create_text(
            10,
            10,
            anchor="nw",
            text=f"Счет: {score}",
            fill=self.TEXT_COLOR,
            font=("Arial", 14, "bold"),
        )

        if paused and snake.alive:
            self._draw_center_message("ПАУЗА\nНажмите Space для продолжения")

        if not snake.alive:
            self._draw_center_message(
                f"ИГРА ОКОНЧЕНА! Счет: {score}\nНажмите R для рестарта"
            )

    def _draw_cell(self, grid_x: int, grid_y: int, color: str) -> None:
        x1 = grid_x * self.cell_size
        y1 = grid_y * self.cell_size
        x2 = x1 + self.cell_size
        y2 = y1 + self.cell_size
        self.canvas.create_rectangle(
            x1, y1, x2, y2, fill=color, outline=self.BG_COLOR
        )

    def _draw_center_message(self, text: str) -> None:
        width = int(self.canvas["width"])
        height = int(self.canvas["height"])
        self.canvas.create_text(
            width // 2,
            height // 2,
            text=text,
            fill=self.TEXT_COLOR,
            font=("Arial", 18, "bold"),
            justify="center",
        )
