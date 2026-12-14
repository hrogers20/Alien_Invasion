class Settings:
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        self.fleet_drop_speed = 10
        self.zigzag_distance = 20
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullets_allowed = 6
        self.speedup_scale = 1.1
        self.initialize_dynamic_settings()
    
    def initialize_dynamic_settings(self):
        self.alien_speed = 5
        self.bullet_speed = 10
        self.ship_speed = 2

    def increase_speed(self):
        self.alien_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.ship_speed *= self.speedup_scale