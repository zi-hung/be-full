from config import HUNGER_LOSS_PER_MINUTE, HP_LOSS_PER_SECOND_ZERO_SATIETY

class Player:
    def __init__(self, hp, atk, satiety):
        self.max_hp = hp
        self.hp = hp
        self.atk = atk
        self.max_satiety = satiety + 20
        self.satiety = satiety

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = Player.clamp(value, 0, self.max_hp)

    @property
    def satiety(self):
        return self._satiety

    @satiety.setter
    def satiety(self, value):
        self._satiety = Player.clamp(value, 0, self.max_satiety)

    def __str__(self):
        return f"饱食度 {self._satiety:.0f}/{self.max_satiety:.0f} | 生命值 {self._hp:.0f}/{self.max_hp:.0f}"

    def update(self, dt):
        self.satiety -= dt * (HUNGER_LOSS_PER_MINUTE / 60)
        if self._satiety <= 0:
            self.hp -= dt * HP_LOSS_PER_SECOND_ZERO_SATIETY
        
    def is_alive(self):
        return self._hp > 0

    @staticmethod
    def clamp(value, low, high):
        return max(low, min(high, value))




