"""
Main game logic for Snake.
"""
import sys
from enum import Enum, auto
from typing import Optional
import pygame

from .config import CONFIG
from .snake import Snake
from .food import Food
from .direction import Direction


class GameState(Enum):
    """Game states."""
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()


class SnakeGame:
    """
    Main game class implementing the Snake game.
    
    Architecture follows clean code principles:
    - Single responsibility: Each class handles one thing
    - Dependency injection: Config passed to components
    - Separation of concerns: Game logic vs rendering
    """
    
    def __init__(self) -> None:
        # Initialize pygame
        pygame.init()
        pygame.display.set_caption(CONFIG.WINDOW_TITLE)
        
        # Create window
        self._screen = pygame.display.set_mode(
            (CONFIG.WINDOW_WIDTH, CONFIG.WINDOW_HEIGHT)
        )
        self._clock = pygame.time.Clock()
        
        # Initialize fonts
        self._title_font = pygame.font.Font(None, CONFIG.FONT_SIZE_TITLE)
        self._score_font = pygame.font.Font(None, CONFIG.FONT_SIZE_SCORE)
        self._info_font = pygame.font.Font(None, CONFIG.FONT_SIZE_INFO)
        
        # Game entities
        self._snake = Snake()
        self._food = Food()
        
        # Game state
        self._state = GameState.MENU
        self._speed = CONFIG.INITIAL_SPEED
        self._high_score = 0
    
    def run(self) -> None:
        """Main game loop."""
        while True:
            self._handle_events()
            self._update()
            self._render()
            self._clock.tick(self._speed)
    
    def _handle_events(self) -> None:
        """Process input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
    
    def _handle_keydown(self, key: int) -> None:
        """Handle key press events."""
        if self._state == GameState.MENU:
            self._handle_menu_input(key)
        elif self._state == GameState.PLAYING:
            self._handle_playing_input(key)
        elif self._state == GameState.PAUSED:
            self._handle_paused_input(key)
        elif self._state == GameState.GAME_OVER:
            self._handle_game_over_input(key)
    
    def _handle_menu_input(self, key: int) -> None:
        """Handle input in menu state."""
        key_map = {
            pygame.K_UP: Direction.UP,
            pygame.K_DOWN: Direction.DOWN,
            pygame.K_LEFT: Direction.LEFT,
            pygame.K_RIGHT: Direction.RIGHT,
            pygame.K_w: Direction.UP,
            pygame.K_s: Direction.DOWN,
            pygame.K_a: Direction.LEFT,
            pygame.K_d: Direction.RIGHT,
        }
        
        if key in key_map:
            self._snake.set_direction(key_map[key])
        
        if key == pygame.K_RETURN or key == pygame.K_SPACE:
            self._start_game()
        elif key == pygame.K_q:
            pygame.quit()
            sys.exit()
    
    def _handle_playing_input(self, key: int) -> None:
        """Handle input in playing state."""
        key_map = {
            pygame.K_UP: Direction.UP,
            pygame.K_DOWN: Direction.DOWN,
            pygame.K_LEFT: Direction.LEFT,
            pygame.K_RIGHT: Direction.RIGHT,
            pygame.K_w: Direction.UP,
            pygame.K_s: Direction.DOWN,
            pygame.K_a: Direction.LEFT,
            pygame.K_d: Direction.RIGHT,
        }
        
        if key in key_map:
            self._snake.set_direction(key_map[key])
        
        if key == pygame.K_ESCAPE or key == pygame.K_p:
            self._state = GameState.PAUSED
        elif key == pygame.K_q:
            self._state = GameState.MENU
    
    def _handle_paused_input(self, key: int) -> None:
        """Handle input in paused state."""
        if key == pygame.K_ESCAPE or key == pygame.K_p:
            self._state = GameState.PLAYING
        elif key == pygame.K_q:
            self._state = GameState.MENU
        elif key == pygame.K_r:
            self._start_game()
    
    def _handle_game_over_input(self, key: int) -> None:
        """Handle input in game over state."""
        if key == pygame.K_RETURN or key == pygame.K_SPACE:
            self._start_game()
        elif key == pygame.K_q:
            self._state = GameState.MENU
        elif key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
    
    def _update(self) -> None:
        """Update game state."""
        if self._state == GameState.PLAYING:
            self._snake.move()
            
            # Check food collision
            if self._snake.check_food_collision(self._food.position):
                self._snake.grow()
                self._food._respawn()
                
                # Increase speed
                if self._speed < CONFIG.MAX_SPEED:
                    self._speed += CONFIG.SPEED_INCREMENT
            
            # Check game over
            if self._snake.check_collision():
                if self._snake.score > self._high_score:
                    self._high_score = self._snake.score
                self._state = GameState.GAME_OVER
    
    def _render(self) -> None:
        """Render the game."""
        # Fill background
        self._screen.fill(CONFIG.COLOR_BACKGROUND)
        
        if self._state == GameState.MENU:
            self._render_menu()
        elif self._state == GameState.PLAYING:
            self._render_game()
            self._render_score()
        elif self._state == GameState.PAUSED:
            self._render_game()
            self._render_paused()
        elif self._state == GameState.GAME_OVER:
            self._render_game()
            self._render_game_over()
        
        pygame.display.flip()
    
    def _render_menu(self) -> None:
        """Render menu screen."""
        # Title
        title = self._title_font.render("🐍 SNAKE", True, CONFIG.COLOR_TEXT)
        title_rect = title.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, 150))
        self._screen.blit(title, title_rect)
        
        # Subtitle
        subtitle = self._info_font.render("Classic Arcade Game", True, (150, 150, 150))
        subtitle_rect = subtitle.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, 200))
        self._screen.blit(subtitle, subtitle_rect)
        
        # Instructions
        instructions = [
            "🎮 Use Arrow Keys or WASD to move",
            "␣ Press SPACE or ENTER to start",
            "❓ Press P to pause during game",
            "👋 Press Q to quit",
        ]
        
        y_offset = 300
        for instruction in instructions:
            text = self._info_font.render(instruction, True, (180, 180, 180))
            text_rect = text.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, y_offset))
            self._screen.blit(text, text_rect)
            y_offset += 35
        
        # High score
        if self._high_score > 0:
            high_score_text = self._score_font.render(
                f"🏆 High Score: {self._high_score}", 
                True, 
                (255, 200, 0)
            )
            hs_rect = high_score_text.get_rect(
                center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT - 80)
            )
            self._screen.blit(high_score_text, hs_rect)
    
    def _render_game(self) -> None:
        """Render the game elements."""
        # Draw border
        pygame.draw.rect(
            self._screen, 
            CONFIG.COLOR_BORDER, 
            (0, 0, CONFIG.WINDOW_WIDTH, CONFIG.WINDOW_HEIGHT),
            2
        )
        
        # Draw food
        self._food.draw(self._screen)
        
        # Draw snake
        self._snake.draw(self._screen)
    
    def _render_score(self) -> None:
        """Render current score."""
        score_text = self._score_font.render(
            f"Score: {self._snake.score}", 
            True, 
            CONFIG.COLOR_TEXT
        )
        self._screen.blit(score_text, (10, 10))
        
        # Speed indicator
        speed_text = self._info_font.render(
            f"Speed: {int(self._speed)}", 
            True, 
            (150, 150, 150)
        )
        self._screen.blit(speed_text, (10, 40))
    
    def _render_paused(self) -> None:
        """Render paused overlay."""
        # Darken background
        overlay = pygame.Surface((CONFIG.WINDOW_WIDTH, CONFIG.WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self._screen.blit(overlay, (0, 0))
        
        # Paused text
        paused = self._title_font.render("⏸ PAUSED", True, CONFIG.COLOR_TEXT)
        paused_rect = paused.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2 - 30))
        self._screen.blit(paused, paused_rect)
        
        info = self._info_font.render("Press P or ESC to resume", True, (150, 150, 150))
        info_rect = info.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2 + 20))
        self._screen.blit(info, info_rect)
    
    def _render_game_over(self) -> None:
        """Render game over screen."""
        # Darken background
        overlay = pygame.Surface((CONFIG.WINDOW_WIDTH, CONFIG.WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self._screen.blit(overlay, (0, 0))
        
        # Game Over text
        game_over = self._title_font.render("💀 GAME OVER", True, (255, 80, 80))
        go_rect = game_over.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2 - 60))
        self._screen.blit(game_over, go_rect)
        
        # Final score
        score_text = self._score_font.render(
            f"Final Score: {self._snake.score}", 
            True, 
            CONFIG.COLOR_TEXT
        )
        score_rect = score_text.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2))
        self._screen.blit(score_text, score_rect)
        
        # High score
        if self._snake.score >= self._high_score:
            new_high = self._score_font.render(
                "🎉 New High Score!", 
                True, 
                (255, 200, 0)
            )
            new_high_rect = new_high.get_rect(
                center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2 + 35)
            )
            self._screen.blit(new_high, new_high_rect)
        
        # Instructions
        info = self._info_font.render("Press SPACE to play again or Q for menu", True, (150, 150, 150))
        info_rect = info.get_rect(center=(CONFIG.WINDOW_WIDTH // 2, CONFIG.WINDOW_HEIGHT // 2 + 80))
        self._screen.blit(info, info_rect)
    
    def _start_game(self) -> None:
        """Start a new game."""
        self._snake.reset()
        self._food._respawn()
        self._speed = CONFIG.INITIAL_SPEED
        self._state = GameState.PLAYING