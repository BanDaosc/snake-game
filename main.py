#!/usr/bin/env python3
"""
Snake Game - Entry Point

A classic Snake game implemented with Python and Pygame.
Following clean architecture and professional coding standards.

Usage:
    python main.py

Controls:
    Arrow Keys / WASD - Move snake
    SPACE / ENTER - Start game / Restart
    P / ESC - Pause game
    Q - Quit to menu
"""

import sys
from src.game import SnakeGame


def main() -> None:
    """Main entry point for the Snake game."""
    try:
        game = SnakeGame()
        game.run()
    except KeyboardInterrupt:
        print("\n👋 Game terminated by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()