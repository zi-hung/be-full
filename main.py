import pygame

from clock import GameClock
from player import Player, clamp

def set_new_game():
    return (GameClock(), Player(100.0, 10.0, 80.0))

if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    centerX = screen.get_rect().centerx
    centerY = screen.get_rect().centery
    
    pygame.display.set_caption("Be-Full")

    gameclock, bob = set_new_game()

    
    font = pygame.font.Font(None, 36)
    conspicuous_font = pygame.font.Font(None, 80)
    
    running = True
    game_over = False
    speed = 1000

    clock = pygame.time.Clock()
    while running:
        # 事件更新
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                gameclock, bob = set_new_game()
                game_over = False


        # 数据更新
        dt = clamp(clock.tick(60) / 1000, 0, 0.1) # clamp 封顶, 避免卡顿引起 dt 过大, 画面跳跃
        game_dt = dt * speed


        is_daytime = gameclock.is_daytime
        # 根据玩家状态判断是否更新
        if not game_over:
            gameclock.update(game_dt)
            bob.update(game_dt)            
            
            #判断玩家状态
            if not bob.is_alive():
                game_over = True


        surfaces = []

        # 做字体
        if not game_over:
            info_display = f"DAY [{gameclock.day:.0f}] | [{gameclock.second:.0f}] second\nSatiety: [{bob.satiety:.0f}]\nHP: [{bob.hp:.0f}]"
            
            info_surface = font.render(info_display, antialias=True, color=(37, 37, 53) if is_daytime else (245, 230, 200))

            surfaces.append((info_surface, info_surface.get_rect(topleft=(20, 20))))
        else:
            gameover_display = "Game Over"
            survived_days_display = f"You Survived for {gameclock.day:.0f} {'Days' if gameclock.day > 1 else 'Day'}"
            restart_display = "Press R to Restart"
            
            youdied_surface = conspicuous_font.render(gameover_display, antialias=True, color=(220, 53, 69))
            survived_days_surface = font.render(survived_days_display, antialias=True, color=(235, 235, 240))
            restart_surface = font.render(restart_display, antialias=True, color=((110, 110, 120)))

            surfaces.append((youdied_surface, youdied_surface.get_rect(center=(centerX, centerY * 0.8))))
            surfaces.append((survived_days_surface, survived_days_surface.get_rect(center=(centerX, centerY * 1.1))))
            surfaces.append((restart_surface, restart_surface.get_rect(bottomright=(screen.get_width() - 20, screen.get_height() - 20))))
        
        # 后台渲染
        if game_over:
            screen.fill((35, 35, 40))
        else:
            screen.fill((135, 206, 235) if is_daytime else (16, 27, 56))
        
        for surface, rect in surfaces:
            screen.blit(surface, rect)
            


        # 窗口显示
        pygame.display.flip()


    pygame.quit()
