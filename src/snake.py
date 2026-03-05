"""
Snake entity for the Snake game.
"""
from typing import List, Tuple, Optional
import pygame

from .config import CONFIG
from .direction import Direction


class Snake:
    """Represents the snake player."""
    
    def __init__(self) -> None:
        self._body: List[Tuple[int, int]] = []
        self._direction: Direction = Direction.RIGHT
        self._next_direction: Direction = Direction.RIGHT
        self._score: int = 0
        self._reset()
    
    def _reset(self) -> None:
        """Reset snake to initial state."""
        # Start in the middle of the screen
        start_x = (CONFIG.GRID_WIDTH // 2) * CONFIG.GRID_SIZE
        start_y = (CONFIG.GRID_HEIGHT // 2) * CONFIG.GRID_SIZE
        
        # Create initial snake body (moving right)
        self._body = [
            (start_x, start_y),
            (start_x - CONFIG.GRID_SIZE, start_y),
            (start_x - 2 * CONFIG.GRID_SIZE, start_y),
        ]
        self._direction = Direction.RIGHT
        self._next_direction = Direction.RIGHT
        self._score = 0
    
    @property
    def body(self) -> List[Tuple[int, int]]:
        """Get the snake body segments."""
        return self._body
    
    @property
    def head(self) -> Tuple[int, int]:
        """Get the snake head position."""
        return self._body[0]
    
    @property
    def direction(self) -> Direction:
        """Get current movement direction."""
        return self._direction
    
    @property
    def score(self) -> int:
        """Get current score."""
        return self._score
    
    def set_direction(self, direction: Direction) -> None:
        """Set the next direction (prevents 180° turns)."""
        if direction != self._direction.opposite():
            self._next_direction = direction
    
    def move(self) -> None:
        """Move the snake one step in the current direction."""
        # Update direction (applied after move to prevent rapid reversals)
        self._direction = self._next_direction
        
        # Calculate new head position
        dx, dy = self._direction.value
        head_x, head_y = self._body[0]
        new_head = (
            head_x + dx * CONFIG.GRID_SIZE,
            head_y + dy * CONFIG.GRID_SIZE
        )
        
        # Add new head
        self._body.insert(0, new_head)
        
        # Remove tail (snake moves forward)
        self._body.pop()
    
    def grow(self) -> None:
        """Add a new tail segment (called when eating food)."""
        # Duplicate the tail to make the snake longer
        self._body.append(self._body[-1])
        self._score += CONFIG.FOOD_SCORE
    
    def check_collision(self) -> bool:
        """Check if snake has collided with itself or walls."""
        head = self._body[0]
        
        # Wall collision
        if (head[0] < 0 or head[0] >= CONFIG.WINDOW_WIDTH or
            head[1] < 0 or head[1] >= CONFIG.WINDOW_HEIGHT):
            return True
        
        # Self collision (check if head overlaps with body)
        if self._body[0] in self._body[1:]:
            return True
        
        return False
    
    def check_food_collision(self, food_position: Tuple[int, int]) -> bool:
        """Check if snake head is on food position."""
        return self._body[0] == food_position
    
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the snake on the given surface."""
        for i, segment in enumerate(self._body):
            # Alternate colors for body segments
            if i == 0:
                color = CONFIG.COLOR_SNAKE_HEAD
            elif i % 2 == 0:
                color = CONFIG.COLOR_SNAKE_BODY_ALT
            else:
                color = CONFIG.COLOR_SNAKE_BODY
            
            # Draw segment with slight overlap for smoother look
            rect = pygame.Rect(
                segment[0] + 1,
                segment[1] + 1,
                CONFIG.GRID_SIZE - 2,
                CONFIG.GRID_SIZE - 2
            )
            pygame.draw.rect(surface, color, rect, border_radius=3)
            
            # Draw eyes on head
            if i == 0:
                self._draw_eyes(surface, segment)
    
    def _draw_eyes(self, surface: pygame.Surface, position: Tuple[int, int]) -> None:
        """Draw eyes on the snake head."""
        eye_size = 4
        eye_offset = 5
        
        # Calculate eye positions based on direction
        dx, dy = self._direction.value
        
        if dx == 0:  # Moving vertically
            left_eye = (
                position[0] + CONFIG.GRID_SIZE // 3,
                position[1] + CONFIG.GRID_SIZE // 2 - eye_offset - (dy * 2)
            )
            right_eye = (
                position[0] + 2 * CONFIG.GRID_SIZE // 3,
                position[1] + CONFIG.GRID_SIZE // 2 - eye_offset - (dy * 2)
            )
        else:  # Moving horizontally
            left_eye = (
                position[0] + CONFIG.GRID_SIZE // 2 - eye_offset - (dx * 2),
                position[1] + CONFIG.GRID_SIZE // 3
            )
            right_eye = (
                position[0] + CONFIG.GRID_SIZE // 2 - eye_offset - (dx * 2),
                position[1] + 2 * CONFIG.GRID_SIZE // 3
            )
        
        pygame.draw.circle(surface, (255, 255, 255), left_eye, eye_size)
        pygame.draw.circle(surface, (255, 255, 255), right_eye, eye_size)
        pygame.draw.circle(surface, (0, 0, 0), left_eye, eye_size - 1)
        pygame.draw.circle(surface, (0, 0, 0), right_eye, eye_size - 1)
    
    def reset(self) -> None:
        """Reset the snake to initial state."""
        self._reset()