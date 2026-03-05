"""
Configuration for the Snake game.
"""
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class GameConfig:
    """Immutable game configuration."""
    # Window settings
    WINDOW_WIDTH: int = 800
    WINDOW_HEIGHT: int = 600
    WINDOW_TITLE: str = "🐍 Snake Game"
    
    # Game grid
    GRID_SIZE: int = 20
    GRID_WIDTH: int = WINDOW_WIDTH // GRID_SIZE
    GRID_HEIGHT: int = WINDOW_HEIGHT // GRID_SIZE
    
    # Colors (RGB)
    COLOR_BACKGROUND: Tuple[int, int, int] = (30, 30, 30)
    COLOR_SNAKE_HEAD: Tuple[int, int, int] = (0, 200, 100)
    COLOR_SNAKE_BODY: Tuple[int, int, int] = (0, 180, 80)
    COLOR_SNAKE_BODY_ALT: Tuple[int, int, int] = (0, 160, 70)
    COLOR_FOOD: Tuple[int, int, int] = (255, 80, 80)
    COLOR_FOOD_GLOW: Tuple[int, int, int] = (255, 100, 100)
    COLOR_TEXT: Tuple[int, int, int] = (255, 255, 255)
    COLOR_BORDER: Tuple[int, int, int] = (60, 60, 60)
    
    # Game settings
    INITIAL_SPEED: int = 10  # Frames per second
    SPEED_INCREMENT: float = 0.5  # Speed increase per food eaten
    MAX_SPEED: int = 30
    INITIAL_SNAKE_LENGTH: int = 3
    
    # Scoring
    FOOD_SCORE: int = 10
    
    # Font
    FONT_SIZE_TITLE: int = 48
    FONT_SIZE_SCORE: int = 24
    FONT_SIZE_INFO: int = 16


# Global config instance
CONFIG = GameConfig()