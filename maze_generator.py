"""
Maze Generator Module
Implements Depth-First Search (DFS) based recursive backtracking algorithm
for generating perfect mazes.
"""

import random

class MazeGenerator:
    """Generate mazes using DFS recursive backtracking algorithm"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.maze = [[1 for _ in range(width)] for _ in range(height)]
        
    def generate(self):
        """Generate a maze and return it as a 2D array"""
        # Start from position (1, 1)
        self._carve_passages(1, 1)
        
        # Ensure start and end are open
        self.maze[1][1] = 0
        self.maze[self.height - 2][self.width - 2] = 0
        
        return self.maze
    
    def _carve_passages(self, x, y):
        """Recursively carve passages in the maze using DFS"""
        # Directions: right, down, left, up
        directions = [(2, 0), (0, 2), (-2, 0), (0, -2)]
        random.shuffle(directions)
        
        self.maze[y][x] = 0  # Mark current cell as path
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds
            if (0 < nx < self.width - 1 and 
                0 < ny < self.height - 1 and 
                self.maze[ny][nx] == 1):
                
                # Carve through the wall between current and next cell
                wall_x = x + dx // 2
                wall_y = y + dy // 2
                self.maze[wall_y][wall_x] = 0
                
                # Recursively carve from the new cell
                self._carve_passages(nx, ny)
    
    def print_maze(self):
        """Print the maze to console (for debugging)"""
        for row in self.maze:
            print(''.join(['#' if cell == 1 else ' ' for cell in row]))

# Test the maze generator
if __name__ == "__main__":
    gen = MazeGenerator(21, 15)
    maze = gen.generate()
    gen.print_maze()
