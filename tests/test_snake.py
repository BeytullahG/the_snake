"""Тесты логики игры «Изгиб Питона»."""

import os

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')

import the_snake as game  # noqa: E402


def test_game_object_defaults():
    """GameObject стоит в центре поля."""
    obj = game.GameObject()
    assert obj.position == game.CENTER


def test_apple_inside_field():
    """Яблоко всегда появляется внутри поля и по сетке."""
    apple = game.Apple()
    for _ in range(200):
        apple.randomize_position()
        x, y = apple.position
        assert 0 <= x < game.SCREEN_WIDTH and 0 <= y < game.SCREEN_HEIGHT
        assert x % game.GRID_SIZE == 0 and y % game.GRID_SIZE == 0
    assert apple.body_color == (255, 0, 0)


def test_snake_initial_state():
    """Змейка стартует длиной 1, в центре, движется вправо."""
    snake = game.Snake()
    assert snake.length == 1
    assert snake.positions == [game.CENTER]
    assert snake.direction == game.RIGHT
    assert snake.next_direction is None
    assert snake.body_color == (0, 255, 0)


def test_snake_moves_right():
    """После move() голова сдвигается на одну клетку вправо."""
    snake = game.Snake()
    snake.move()
    x, y = game.CENTER
    assert snake.get_head_position() == (x + game.GRID_SIZE, y)
    assert len(snake.positions) == 1


def test_snake_wraps_through_wall():
    """Змейка проходит сквозь стену и появляется с другой стороны."""
    snake = game.Snake()
    snake.positions = [(game.SCREEN_WIDTH - game.GRID_SIZE, 0)]
    snake.move()
    assert snake.get_head_position() == (0, 0)
    snake.direction = game.UP
    snake.move()
    assert snake.get_head_position() == (0, game.SCREEN_HEIGHT - game.GRID_SIZE)


def test_snake_grows():
    """При увеличении length хвост не удаляется."""
    snake = game.Snake()
    snake.length += 1
    snake.move()
    assert len(snake.positions) == 2


def test_snake_reset():
    """reset() возвращает змейку в исходное состояние."""
    snake = game.Snake()
    snake.length = 5
    for _ in range(5):
        snake.move()
    snake.reset()
    assert snake.length == 1
    assert snake.positions == [game.CENTER]
