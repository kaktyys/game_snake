import unittest
from src.snake_model import Food, Snake


class TestSnakeModel(unittest.TestCase):
    def test_snake_moves_forward(self) -> None:
        snake = Snake(10, 10)
        initial_head = snake.body[0]
        snake.move((0, 0))
        self.assertEqual(snake.body[0], (initial_head[0] + 1, initial_head[1]))

    def test_snake_grows_on_eating_food(self) -> None:
        snake = Snake(10, 10)
        initial_length = len(snake.body)
        next_cell = (snake.body[0][0] + 1, snake.body[0][1])
        ate = snake.move(next_cell)
        self.assertTrue(ate)
        self.assertEqual(len(snake.body), initial_length + 1)

    def test_wall_collision_kills_snake(self) -> None:
        snake = Snake(5, 5)
        for _ in range(5):
            snake.move((0, 0))
        self.assertFalse(snake.alive)

    def test_food_spawns_outside_snake(self) -> None:
        snake = Snake(5, 5)
        food = Food(5, 5)
        food.spawn(snake.body)
        self.assertNotIn(food.position, snake.body)


if __name__ == "__main__":
    unittest.main()
