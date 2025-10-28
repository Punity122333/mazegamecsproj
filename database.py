"""
Database Module
Handles MySQL database connectivity and operations for storing player scores.
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime

class Database:
    """Database handler for player scores"""
    
    def __init__(self):
        """Initialize database connection"""
        self.connection = None
        self.cursor = None
        self.connect()
        
    def connect(self):
        """Connect to MySQL database"""
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',  
                password='pa5678,.',  
                database='maze_game'
            )
            
            if self.connection.is_connected():
                self.cursor = self.connection.cursor()
                print("Successfully connected to MySQL database")
                self.create_table()
                
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            print("Game will continue without database functionality.")
            self.connection = None
            self.cursor = None  # ensure consistent state

    def ensure_cursor(self):
        """Ensure a cursor exists for an active connection"""
        if self.connection and self.connection.is_connected() and self.cursor is None:
            try:
                self.cursor = self.connection.cursor()
            except Error:
                self.cursor = None

    def create_table(self):
        """Create the player_scores table if it doesn't exist"""
        if not self.connection:
            return
            
        self.ensure_cursor()
        if not self.cursor:
            print("No DB cursor available; skip table creation.")
            return
            
        try:
            create_table_query = """
            CREATE TABLE IF NOT EXISTS player_scores (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                score INT NOT NULL,
                time_taken FLOAT NOT NULL,
                date_played DATETIME NOT NULL,
                INDEX idx_score (score),
                INDEX idx_date (date_played)
            )
            """
            self.cursor.execute(create_table_query)
            self.connection.commit()
            print("Table 'player_scores' ready")
            
        except Error as e:
            print(f"Error creating table: {e}")
    
    def save_score(self, name, score, time_taken):
        """Save a player's score to the database"""
        if not self.connection:
            print("No database connection. Score not saved.")
            return False

        self.ensure_cursor()
        if not self.cursor:
            print("No DB cursor available. Score not saved.")
            return False
            
        try:
            insert_query = """
            INSERT INTO player_scores (name, score, time_taken, date_played)
            VALUES (%s, %s, %s, %s)
            """
            data = (name, score, time_taken, datetime.now())
            
            self.cursor.execute(insert_query, data)
            self.connection.commit()
            
            print(f"Score saved successfully for {name}")
            return True
            
        except Error as e:
            print(f"Error saving score: {e}")
            return False
    
    def get_high_scores(self, limit=10):
        """Retrieve top scores from the database"""
        if not self.connection:
            return []
            
        self.ensure_cursor()
        if not self.cursor:
            print("No DB cursor available. Cannot retrieve high scores.")
            return []
            
        try:
            query = """
            SELECT name, score, time_taken, date_played
            FROM player_scores
            ORDER BY score DESC, time_taken ASC
            LIMIT %s
            """
            self.cursor.execute(query, (limit,)) 
            results = self.cursor.fetchall() 
            
            return results
            
        except Error as e:
            print(f"Error retrieving high scores: {e}")
            return []
    
    def get_player_history(self, name):
        """Get all scores for a specific player"""
        if not self.connection:
            return []
            
        self.ensure_cursor()
        if not self.cursor:
            print("No DB cursor available. Cannot retrieve player history.")
            return []
            
        try:
            query = """
            SELECT score, time_taken, date_played
            FROM player_scores
            WHERE name = %s
            ORDER BY date_played DESC
            """
            self.cursor.execute(query, (name,))
            results = self.cursor.fetchall()
            
            return results
            
        except Error as e:
            print(f"Error retrieving player history: {e}")
            return []
    
    def close(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            if self.cursor:
                try:
                    self.cursor.close()
                except Error:
                    pass
            try:
                self.connection.close()
            except Error:
                pass
            print("Database connection closed")

# Test the database connection
if __name__ == "__main__":
    db = Database()
    
    # Test saving a score
    db.save_score("TestPlayer", 500, 65.3)
    
    # Test retrieving high scores
    high_scores = db.get_high_scores(5)
    print("\nTop 5 High Scores:")
    for i, (name, score, time_taken, date_played) in enumerate(high_scores, 1):
        print(f"{i}. {name}: {score} points ({time_taken:.2f}s) - {date_played}")
    
    db.close()
