"""
Program: Alien Invasion
Author: Hannah Rogers
Purpose: Track and reset game statistics.
Resources: Alien Invasion starter code provided for class.
Date Updated: December 15, 2026
"""

class GameStats:
    """Track statistics for the Alien Invasion game."""
    
    def __init__(self):
        """Initialize the game statistics and inactive game state."""
        self.ships_left = 3
        self.game_active = False
        self.score = 0
        self.max_score = 0
        self.high_score = 0
        self.level = 1
    
    def reset_stats(self):
        """Reset statistics when starting a new game."""
        self.ships_left = 3
        self.score = 0
        self.max_score = 0
        self.level = 1