from config import DAY_LENGTH, DAYTIME_LENGTH, NIGHT_LENGTH

class GameClock:
    def __init__(self):
        self.t = 0

    def __str__(self):
        return f"第 {self.day:.0f} 天 | 第 {self.second:.0f} 秒 | {'白天' if self.is_daytime else '黑夜'}"

    @property
    def day(self):
        return self.t // DAY_LENGTH + 1

    @property
    def second(self):
        return self.t % DAY_LENGTH

    @property
    def is_daytime(self):
        return self.second < DAYTIME_LENGTH
    
    def update(self, dt):
        self.t += dt
