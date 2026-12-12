import time

from clock import GameClock
from player import Player


if __name__ == "__main__":
    start = time.perf_counter()

    speed = 10

    bob = Player(100.0, 10.0, 80.0)
    clock = GameClock()

    previous = time.perf_counter()
    while bob.is_alive():
        now = time.perf_counter()
        dt = now - previous
        previous = now

        game_dt = dt * speed
        bob.update(game_dt)
        clock.update(game_dt)

        print(bob, clock)

        time.sleep(1)

    print(time.perf_counter() - start)

