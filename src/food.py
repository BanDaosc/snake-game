"""
Food entity for the Snake game.
"""
import random
from typing import Tuple
import pygame

from .config import CONFIG


class Food:
    """Represents food that the snake can eat."""
    
    def __init__(self) -> None:
        self._position: Tuple[int, int] = (0, 0)
        self._respawn()
    
    def _respawn(self) -> None:
        """Generate a new random position for food."""
        self._position = (
            random.randint(0, CONFIG.GRID_WIDTH - 1) * CONFIG.GRID_SIZE,
            random.randint(0, CONFIG.GRID_HEIGHT - 1) * CONFIG.GRID_SIZE
        )
    
    @property
    def position(self) -> Tuple[int, int]:
        """Get the current food position (top-left corner)."""
        return self._position
    
    @property
    def rect(self) -> pygame.Rect:
        """Get pygame Rect for collision detection."""
        return pygame.Rect(
            self._position[0] + 2,
            self._position[1] + 2,
            CONFIG.GRID_SIZE - 4,
            CONFIG.GRID_SIZE - 4
        )
    
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the food with a glowing effect."""
        # Draw glow
        glow_rect = pygame.Rect(
            self._position[0] - 2,
            self._position[1] - 2,
            CONFIG.GRID_SIZE + 4,
            CONFIG.GRID_SIZE + 4
        )
        pygame.draw.rect(surface, CONFIG.COLOR_FOOD_GLOW, glow_rect, border_radius=4)
        
        # Draw food
        pygame.draw.rect(surface, CONFIG.COLOR_FOOD, self.rect, border_radius=3)
    
    def check_collision(self, position: Tuple[int, int]) -> bool:
        """Check if the given position overlaps with food."""
        return (
            position[0] == self._position[0] and 
            position[1] == self._position[1]
        )