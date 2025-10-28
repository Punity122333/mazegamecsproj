# Quick Start Guide - Maze Game

## Prerequisites Check

Before running the game, ensure you have:
- [x] Python 3.8+ installed
- [x] Pygame installed (included in virtual environment)
- [ ] MySQL Server installed and running (optional for basic gameplay)

## Option 1: Run with Database (Full Features)

### Step 1: Start MySQL Server

**On Linux:**
```bash
sudo systemctl start mysql
# or
sudo service mysql start
```

**On Windows:**
- Open Services and start MySQL80 service
- Or use MySQL Workbench

**On macOS:**
```bash
mysql.server start
```

### Step 2: Create Database

Open MySQL command line:
```bash
mysql -u root -p
```

Run these commands:
```sql
CREATE DATABASE maze_game;
EXIT;
```

### Step 3: Update Database Credentials

Edit `database.py` (lines 20-24):
```python
self.connection = mysql.connector.connect(
    host='localhost',
    user='root',           # Your MySQL username
    password='yourpass',   # Your MySQL password
    database='maze_game'
)
```

### Step 4: Run the Game

```bash
# Activate virtual environment (if not already activated)
source csgameenv/bin/activate  # Linux/Mac
# or
csgameenv\Scripts\activate  # Windows

# Run the game
python maze_game.py
```

## Option 2: Run WITHOUT Database (Quick Test)

The game automatically handles database connection failures and will run without saving scores.

Just run:
```bash
python maze_game.py
```

You'll see a message: "Game will continue without database functionality."
You can still play the full game, but scores won't be saved.

## Controls

```
Movement:
  ↑ or W - Move Up
  ↓ or S - Move Down
  ← or A - Move Left
  → or D - Move Right

Other:
  ESC - Quit Game
  R - Restart (after winning)
```

## Gameplay Tips

1. **Starting Position**: Your blue circle starts near the top-left
2. **Goal**: Navigate to the green "GOAL" tile (bottom-right area)
3. **Coins**: Collect golden coins for 100 points each
4. **Timer**: Try to complete the maze as fast as possible
5. **Walls**: Dark gray blocks - you can't pass through them

## What to Expect

1. **Game Window Opens**: 800x600 pixel window with the maze
2. **HUD Display**: 
   - Time elapsed (top of HUD)
   - Coins collected (middle)
   - Current score (right side)
3. **Victory Screen**: Shows stats and name entry prompt

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pygame'"
**Solution:**
```bash
pip install pygame
```

### Issue: "ModuleNotFoundError: No module named 'mysql'"
**Solution:**
```bash
pip install mysql-connector-python
```

### Issue: "Error connecting to MySQL"
**Solutions:**
1. Check if MySQL server is running
2. Verify username/password in `database.py`
3. Ensure `maze_game` database exists
4. **OR** just play without database - game will work fine!

### Issue: Game window is too large for screen
**Solution:** Edit `maze_game.py` lines 17-18:
```python
SCREEN_WIDTH = 640  # Reduce from 800
SCREEN_HEIGHT = 480  # Reduce from 600
```

### Issue: Game runs too slow
**Solution:** Edit `maze_game.py` line 20:
```python
FPS = 30  # Reduce from 60
```

## Testing the Game

### Basic Test Run
```bash
# Just run and make sure window opens
python maze_game.py
```

### Test Maze Generation
```bash
# Run the maze generator standalone
python maze_generator.py
```

### Test Database Connection
```bash
# Run database module standalone
python database.py
```

## Default Configuration

- **Maze Size**: 15x13 cells
- **Cell Size**: 40 pixels
- **Number of Coins**: 10
- **Screen Resolution**: 800x600
- **Frame Rate**: 60 FPS

## Customization Ideas

Want to modify the game? Here are some easy changes:

### Make Larger Mazes
In `maze_game.py` (lines 21-22):
```python
MAZE_WIDTH = 25   # Increase from 15
MAZE_HEIGHT = 19  # Increase from 13
```

### Add More Coins
In `maze_game.py` (line 127):
```python
self.place_coins(20)  # Increase from 10
```

### Change Colors
In `maze_game.py` (lines 25-34), modify any color:
```python
BLUE = (0, 100, 255)    # Player color
GREEN = (0, 255, 0)     # Goal color
GOLD = (255, 215, 0)    # Coin color
```

### Adjust Coin Points
In `maze_game.py` (line 272 and 433):
```python
score = self.player.coins_collected * 200  # Change from 100
```

## Project Files Overview

```
maze_game.py         - Main game (run this!)
maze_generator.py    - Maze creation algorithm
database.py          - Database handling
requirements.txt     - Package dependencies
setup_database.sql   - SQL setup script
README.md           - Full documentation
QUICKSTART.md       - This file
```

## Next Steps After Running

1. ✅ Play the game and reach the goal
2. ✅ Try to collect all coins
3. ✅ Beat your best time
4. ✅ Set up database to save high scores
5. ✅ Customize the game to your liking

## Getting Help

If you encounter issues:
1. Check the troubleshooting section above
2. Read the full README.md for detailed info
3. Verify all dependencies are installed
4. Check that you're using Python 3.8+

## Success Indicators

✓ Game window opens successfully
✓ Maze is visible and playable
✓ Player (blue circle) responds to controls
✓ Coins appear in the maze
✓ Timer counts up
✓ Victory screen appears when reaching goal

## Have Fun!

The game is ready to play! Navigate through the maze, collect coins, and beat your best time. If you want score persistence, set up MySQL following Option 1 above.

---
**Quick Start Version 1.0**  
**Last Updated:** October 2025
