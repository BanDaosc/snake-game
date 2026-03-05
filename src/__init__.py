"""Snake Game - A classic arcade game implemented with Python."""

__version__ = "1.0.0"
__author__ = "BanDaosc"
__description__ = "A classic Snake game with clean architecture"

from .snake import Snake
from .food import Food
from .direction import Direction
from .game import SnakeGame, GameState
from .config import CONFIG, GameConfig

__all__ = [
    "Snake",
    "Food", 
    "Direction",
    "SnakeGame",
    "GameState",
    "CONFIG",
    "GameConfig",
]