import time

from clock import GameClock
from player import Player 


if __name__ == "__main__":
    speed = 1

    bob = Player(100.0, 10.0, 80.0)
    clock = GameClock()

    previous = time.perf_counter()
    while bob.is_alive():
        now = time.perf_counter()
        dt = now - previous
        previous = now

        bob.update(dt if speed == 1 else speed)
        clock.update(dt if speed == 1 else speed)

        print(bob, clock)

        time.sleep(1)

