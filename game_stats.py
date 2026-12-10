class GameStats:
    def __init__(self):
        self.ships_left = 3
        self.game_active = False
    
    def reset_stats(self):
        self.ships_left = 3