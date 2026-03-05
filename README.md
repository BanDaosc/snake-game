# 🐍 Snake Game

<div align="center">

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-2.5+-green.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

A classic Snake game implemented with Python and Pygame, following clean architecture and professional coding standards.

</div>

---

## ✨ Features

- 🎮 **Classic Gameplay** - Traditional snake game with modern visuals
- 🏆 **Score System** - Track your current score and high score
- ⚡ **Progressive Difficulty** - Speed increases as you eat more food
- 🎨 **Polished UI** - Dark theme with smooth animations
- ⌨️ **Dual Controls** - Support for both Arrow keys and WASD
- ⏸️ **Pause/Resume** - Pause anytime during gameplay
- 🔄 **Clean Architecture** - Professional code structure

---

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- Pygame 2.5 or higher

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/BanDaosc/snake-game.git
   cd snake-game
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the game**
   ```bash
   python main.py
   ```

---

## 🎯 How to Play

| Key | Action |
|-----|--------|
| ↑ / W | Move Up |
| ↓ / S | Move Down |
| ← / A | Move Left |
| → / D | Move Right |
| SPACE / ENTER | Start / Restart |
| P / ESC | Pause / Resume |
| Q | Quit to Menu |

### Objective
Eat the red food to grow longer and increase your score. Avoid hitting walls and your own tail!

---

## 📁 Project Structure

```
snake-game/
├── src/                    # Source code
│   ├── __init__.py        # Package initialization
│   ├── game.py            # Main game logic
│   ├── snake.py           # Snake entity
│   ├── food.py            # Food entity
│   ├── direction.py       # Direction enum
│   └── config.py          # Configuration
├── assets/                 # Assets (images, sounds)
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── .gitignore             # Git ignore rules
├── LICENSE                # MIT License
└── README.md              # This file
```

---

## 🏗️ Architecture

This project follows **Clean Architecture** principles:

```
┌─────────────────────────────────────────┐
│           Presentation Layer            │
│  (game.py - Rendering & User Input)     │
├─────────────────────────────────────────┤
│            Domain Layer                 │
│  (snake.py, food.py - Game Entities)   │
├─────────────────────────────────────────┤
│          Configuration Layer            │
│  (config.py - Settings & Constants)    │
└─────────────────────────────────────────┘
```

### Design Principles Applied

- **Single Responsibility**: Each class handles one specific task
- **Dependency Injection**: Configuration passed through constructors
- **Separation of Concerns**: Game logic, rendering, and input handling are separated
- **Immutable Configuration**: Using frozen dataclasses for constants

---

## 🚀 Future Enhancements

- [ ] Sound effects and background music
- [ ] Multiple difficulty levels
- [ ] Wall-less (wrap-around) mode
- [ ] Mobile touch controls
- [ ] AI opponent
- [ ] Online leaderboard

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Original Snake game concept
- Pygame community
- All contributors and players

---

<div align="center">

Made with ❤️ by [BanDaosc](https://github.com/BanDaosc)

</div>