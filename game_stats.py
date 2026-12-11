class GameStats:
    def __init__(self):
        self.ships_left = 3
        self.game_active = True
        self.score = 0
        self.max_score = 0
        self.high_score = 0
        self.level = 1
    
    def reset_stats(self):
        self.ships_left = 3
        self.score = 0
        self.max_score = 0
        self.level = 1