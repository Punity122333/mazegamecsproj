-- Maze Game Database Setup Script
-- Run this script to set up the database for the Maze Game

-- Create database
CREATE DATABASE IF NOT EXISTS maze_game;

-- Use the database
USE maze_game;

-- Create player_scores table
CREATE TABLE IF NOT EXISTS player_scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    score INT NOT NULL,
    time_taken FLOAT NOT NULL,
    date_played DATETIME NOT NULL,
    INDEX idx_score (score DESC),
    INDEX idx_date (date_played DESC)
);

-- Insert sample data (optional)
INSERT INTO player_scores (name, score, time_taken, date_played) VALUES
    ('Sample Player 1', 800, 45.5, NOW()),
    ('Sample Player 2', 600, 52.3, NOW()),
    ('Sample Player 3', 500, 65.8, NOW());

-- Display existing records
SELECT * FROM player_scores ORDER BY score DESC;

-- Show table structure
DESCRIBE player_scores;
