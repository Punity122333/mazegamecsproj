# Maze Game - AISSCE Computer Science Project

A 2D maze game with procedurally generated mazes using Depth-First Search (DFS) algorithm, collectibles, timer, scoring system, and MySQL database integration.

## Project Overview

This project was developed as part of the AISSCE (All India Senior School Certificate Examination) Computer Science curriculum. It demonstrates practical implementation of:
- Python programming
- Pygame library for game development
- MySQL database connectivity
- Algorithm implementation (DFS for maze generation)
- Object-oriented programming principles

## Features

### Core Gameplay
- **Procedurally Generated Mazes**: Each game features a unique maze generated using DFS recursive backtracking algorithm
- **Player Movement**: Smooth tile-based movement with arrow keys or WASD controls
- **Collision Detection**: Proper wall collision handling
- **Goal System**: Navigate to the green goal tile to win

### Game Elements
- **Collectible Coins**: Collect golden coins scattered throughout the maze for bonus points
- **Timer System**: Track your completion time
- **Scoring System**: Earn 100 points per coin collected
- **Victory Screen**: Displays your stats upon completion

### Database Integration
- **Score Persistence**: Player names, scores, and times saved to MySQL database
- **High Score Tracking**: Retrieve and display top scores
- **Player History**: Track individual player performance over time

## Technical Specifications

### Software Requirements
- Python 3.8 or higher
- Pygame 2.1+
- MySQL Server 8.0 or equivalent
- mysql-connector-python

### Hardware Requirements
- Processor: Dual Core 1.6 GHz or higher
- RAM: 1 GB minimum
- Storage: 1 GB disk space
- Display: 1024x768 resolution minimum

## Installation

1. **Clone or Download** this repository

2. **Install Python Dependencies**:
```bash
pip install pygame mysql-connector-python
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

3. **Set Up MySQL Database**:

Create a database named `maze_game`:
```sql
CREATE DATABASE maze_game;
```

4. **Configure Database Connection**:

Edit `database.py` and update the connection parameters:
```python
self.connection = mysql.connector.connect(
    host='localhost',
    user='your_username',      # Your MySQL username
    password='your_password',  # Your MySQL password
    database='maze_game'
)
```

The table will be created automatically when you first run the game.

## How to Run

1. Ensure MySQL server is running
2. Run the main game file:
```bash
python maze_game.py
```

## Controls

- **Arrow Keys** or **W/A/S/D**: Move player
- **ESC**: Quit game
- **R**: Restart game (after winning)
- **Type your name**: Enter name on victory screen
- **ENTER**: Confirm name entry
- **ESC**: Skip name entry

## Game Rules

1. Navigate from the blue starting position (top-left area) to the green GOAL tile (bottom-right area)
2. Collect golden coins along the way for bonus points (100 points each)
3. Avoid running into walls (dark gray blocks)
4. Complete the maze as quickly as possible
5. Enter your name to save your score to the database

## Project Structure

```
CSGameProj/
├── maze_game.py          # Main game file with game loop and logic
├── maze_generator.py     # DFS-based maze generation algorithm
├── database.py          # MySQL database handler
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── pdf.tex             # Project documentation (LaTeX)
```

## Database Schema

### Table: player_scores

| Column       | Type         | Description                    |
|--------------|--------------|--------------------------------|
| id           | INT          | Primary key (auto-increment)   |
| name         | VARCHAR(100) | Player name                    |
| score        | INT          | Total score                    |
| time_taken   | FLOAT        | Time in seconds                |
| date_played  | DATETIME     | Timestamp of game completion   |

## Algorithm: Maze Generation (DFS)

The maze is generated using Depth-First Search with recursive backtracking:

1. Start with a grid filled with walls
2. Choose a starting cell and mark it as part of the maze
3. Randomly select an unvisited neighbor
4. Remove the wall between the current cell and chosen neighbor
5. Recursively repeat from the new cell
6. Backtrack when no unvisited neighbors remain
7. Result: A perfect maze with one unique path between any two points

## Future Enhancements

- AI-controlled enemies with pathfinding
- Multiple difficulty levels
- Power-ups and special items
- Online leaderboard with cloud database
- Custom maze editor
- Different maze themes (jungle, space, dungeon)
- Sound effects and background music
- Touch screen support for mobile devices

## Credits

**Developed by:**
- Abhik Garai (12I)
- Anushtup Chatterjee (12I)
- Parthiv Pal (12I)
- Shomili Saha (12I)

**School:** Delhi Public School, Ruby Park, Kolkata

**Supervisor:** Mr. Anirban Sinha (Computer Science Teacher)

**Principal:** Mrs. Joyoti Chaudhuri

## Troubleshooting

### Database Connection Issues
- Ensure MySQL server is running
- Verify username and password in `database.py`
- Check that `maze_game` database exists
- The game will run without database if connection fails (scores won't be saved)

### Performance Issues
- Close other applications to free up RAM
- Reduce screen resolution if needed
- Check Python and Pygame versions

### Module Not Found Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify you're running the correct Python version (3.8+)

## License

This project is created for educational purposes as part of AISSCE curriculum.

## Contact

For questions or issues, please contact the development team through Delhi Public School, Ruby Park.

---
**Created:** July 2025  
**Version:** 1.0  
**Python Version:** 3.8+  
**Pygame Version:** 2.1+
