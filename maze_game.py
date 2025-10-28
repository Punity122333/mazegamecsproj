import pygame
import random
import time
import sys
import math
from database import Database
from maze_generator import MazeGenerator
from title_screen import TitleScreen, THEMES
from particle_effects import (
    ParticleSystem,
    AnimationManager,
    PulseAnimation,
    FloatAnimation,
)

pygame.init()

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
HUD_HEIGHT = 45
CELL_SIZE = 24
MAZE_WIDTH = 80
MAZE_HEIGHT = 43
MAZE_OFFSET_Y = HUD_HEIGHT
FPS = 60

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_BLUE = (173, 216, 230)
GOLD = (255, 215, 0)
PURPLE = (147, 51, 234)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)


class Player:
    def __init__(self, x, y, theme="classic"):
        self.x = x
        self.y = y
        self.size = CELL_SIZE - 4
        self.theme = theme
        self.color = THEMES[theme]["player"]
        self.coins_collected = 0
        self.last_x = x
        self.last_y = y

    def move(self, dx, dy, maze):
        new_x = self.x + dx
        new_y = self.y + dy
        if 0 <= new_x < MAZE_WIDTH and 0 <= new_y < MAZE_HEIGHT:
            if maze[new_y][new_x] != 1:
                self.last_x = self.x
                self.last_y = self.y
                self.x = new_x
                self.y = new_y
                return True
        return False

    def draw(self, screen):
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2 + MAZE_OFFSET_Y
        radius = self.size // 2

        glow_layers = [
            (radius * 3, 30),
            (radius * 2.5, 50),
            (radius * 2, 70),
            (radius * 1.5, 100),
        ]

        for glow_radius, alpha in glow_layers:
            glow_surface = pygame.Surface(
                (int(glow_radius * 2), int(glow_radius * 2)), pygame.SRCALPHA
            )
            glow_color = (*self.color[:3], alpha)
            pygame.draw.circle(
                glow_surface,
                glow_color,
                (int(glow_radius), int(glow_radius)),
                int(glow_radius),
            )
            screen.blit(
                glow_surface,
                (int(center_x - glow_radius), int(center_y - glow_radius)),
                special_flags=pygame.BLEND_ALPHA_SDL2,
            )

        pygame.draw.circle(screen, self.color, (center_x, center_y), radius)
        bright_color = tuple(min(255, c + 100) for c in self.color[:3])
        pygame.draw.circle(screen, bright_color, (center_x, center_y), radius // 2)


class Coin:
    def __init__(self, x, y, theme="classic"):
        self.x = x
        self.y = y
        self.collected = False
        self.size = 8
        self.theme = theme
        self.color = THEMES[theme]["coin"]
        self.pulse_offset = random.uniform(0, 6.28)
        self.collect_animation_progress = 0
        self.is_collecting = False

    def update(self, delta_time):
        if self.is_collecting:
            self.collect_animation_progress += delta_time * 5
            if self.collect_animation_progress >= 1.0:
                self.collected = True

    def draw(self, screen, elapsed_time):
        if self.collected:
            return

        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2 + MAZE_OFFSET_Y

        if self.is_collecting:
            progress = self.collect_animation_progress
            scale = 1.0 + progress * 3
            alpha = int(255 * (1.0 - progress))

            for i in range(3):
                ring_progress = min(1.0, progress * 1.5 - i * 0.2)
                if ring_progress > 0:
                    ring_radius = int(self.size * scale * (1 + ring_progress * 2))
                    ring_alpha = int(alpha * (1.0 - ring_progress))
                    ring_surface = pygame.Surface(
                        (ring_radius * 2, ring_radius * 2), pygame.SRCALPHA
                    )
                    ring_color = (*GOLD[:3], ring_alpha)
                    pygame.draw.circle(
                        ring_surface, ring_color, (ring_radius, ring_radius), ring_radius, 3
                    )
                    screen.blit(
                        ring_surface,
                        (center_x - ring_radius, center_y - ring_radius),
                        special_flags=pygame.BLEND_ALPHA_SDL2,
                    )

            coin_radius = int(self.size * scale / 2)
            coin_surface = pygame.Surface(
                (coin_radius * 2, coin_radius * 2), pygame.SRCALPHA
            )
            coin_color = (*self.color[:3], alpha)
            pygame.draw.circle(coin_surface, coin_color, (coin_radius, coin_radius), coin_radius)
            screen.blit(
                coin_surface,
                (center_x - coin_radius, center_y - coin_radius),
                special_flags=pygame.BLEND_ALPHA_SDL2,
            )

            center_radius = int(coin_radius / 2)
            if center_radius > 0:
                center_surface = pygame.Surface(
                    (center_radius * 2, center_radius * 2), pygame.SRCALPHA
                )
                center_color = (*YELLOW[:3], alpha)
                pygame.draw.circle(
                    center_surface, center_color, (center_radius, center_radius), center_radius
                )
                screen.blit(
                    center_surface,
                    (center_x - center_radius, center_y - center_radius),
                    special_flags=pygame.BLEND_ALPHA_SDL2,
                )
        else:
            pulse = math.sin(elapsed_time * 3 + self.pulse_offset) * 0.3 + 0.7

            glow_layers = [
                (self.size * 2, int(40 * pulse)),
                (self.size * 1.5, int(60 * pulse)),
                (self.size * 1.2, int(80 * pulse)),
            ]

            for glow_radius, alpha in glow_layers:
                glow_surface = pygame.Surface(
                    (int(glow_radius * 2), int(glow_radius * 2)), pygame.SRCALPHA
                )
                glow_color = (*self.color[:3], alpha)
                pygame.draw.circle(
                    glow_surface,
                    glow_color,
                    (int(glow_radius), int(glow_radius)),
                    int(glow_radius),
                )
                screen.blit(
                    glow_surface,
                    (int(center_x - glow_radius), int(center_y - glow_radius)),
                    special_flags=pygame.BLEND_ALPHA_SDL2,
                )

            coin_radius = int(self.size * pulse / 2)
            pygame.draw.circle(screen, BLACK, (center_x, center_y), coin_radius + 2)
            pygame.draw.circle(screen, self.color, (center_x, center_y), coin_radius)
            center_radius = int(coin_radius / 2)
            pygame.draw.circle(screen, YELLOW, (center_x, center_y), center_radius)

            if random.random() < 0.05:
                sparkle_offset = random.randint(-coin_radius, coin_radius)
                sparkle_x = center_x + sparkle_offset
                sparkle_y = center_y + random.randint(-coin_radius, coin_radius)
                pygame.draw.circle(screen, WHITE, (sparkle_x, sparkle_y), 1)


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN
        )
        pygame.display.set_caption("Maze Game - AISSCE Project")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 72)
        self.medium_font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 32)
        self.tiny_font = pygame.font.Font(None, 24)
        self.db = Database()
        self.title_screen = TitleScreen(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.game_state = "title"
        self.selected_theme = "classic"
        self.particle_system = ParticleSystem()
        self.animation_manager = AnimationManager()
        self.maze = None
        self.player = None
        self.coins = []
        self.running = True
        self.game_won = False

    def reset_game(self):
        self.maze_gen = MazeGenerator(MAZE_WIDTH, MAZE_HEIGHT)
        self.maze = self.maze_gen.generate()
        self.player = Player(1, 1, self.selected_theme)
        self.goal_x = MAZE_WIDTH - 2
        self.goal_y = MAZE_HEIGHT - 2
        self.coins = []
        self.place_coins(50)
        self.particle_system.clear()
        self.animation_manager.clear()
        self.animation_manager.add_animation("goal_pulse", PulseAnimation(2.0, 0.9, 1.1))
        self.game_won = False
        self.start_time = time.time()
        self.player_name = ""
        self.entering_name = False
        self.game_state = "playing"

    def place_coins(self, num_coins):
        placed = 0
        attempts = 0
        max_attempts = 1000
        while placed < num_coins and attempts < max_attempts:
            x = random.randint(1, MAZE_WIDTH - 2)
            y = random.randint(1, MAZE_HEIGHT - 2)
            if (
                self.maze
                and self.player
                and self.maze[y][x] == 0
                and (x, y) != (self.player.x, self.player.y)
                and (x, y) != (self.goal_x, self.goal_y)
            ):
                if not any(coin.x == x and coin.y == y for coin in self.coins):
                    self.coins.append(Coin(x, y, self.selected_theme))
                    placed += 1
            attempts += 1

    def check_coin_collection(self):
        if not self.player:
            return
        for coin in self.coins:
            if (
                not coin.collected
                and not coin.is_collecting
                and coin.x == self.player.x
                and coin.y == self.player.y
            ):
                coin.is_collecting = True
                self.player.coins_collected += 1
                coin_screen_x = coin.x * CELL_SIZE + CELL_SIZE // 2
                coin_screen_y = coin.y * CELL_SIZE + CELL_SIZE // 2 + MAZE_OFFSET_Y
                self.particle_system.create_coin_collect(
                    coin_screen_x, coin_screen_y, GOLD, coin.color
                )
                self.particle_system.create_explosion(coin_screen_x, coin_screen_y, GOLD, 30)

    def check_win_condition(self):
        if not self.player:
            return False
        if self.player.x == self.goal_x and self.player.y == self.goal_y:
            self.game_won = True
            self.end_time = time.time()
            self.time_taken = self.end_time - self.start_time
            self.entering_name = True
            return True
        return False

    def draw_maze(self):
        if not self.maze:
            return
        theme = THEMES[self.selected_theme]
        for y in range(MAZE_HEIGHT):
            for x in range(MAZE_WIDTH):
                rect = pygame.Rect(
                    x * CELL_SIZE, y * CELL_SIZE + MAZE_OFFSET_Y, CELL_SIZE, CELL_SIZE
                )
                if self.maze[y][x] == 1:
                    pygame.draw.rect(self.screen, theme["wall"], rect)
                    pygame.draw.rect(self.screen, theme["bg"], rect, 1)
                else:
                    pygame.draw.rect(self.screen, theme["path"], rect)
                    pygame.draw.rect(self.screen, GRAY, rect, 1)

        goal_pulse = self.animation_manager.get_animation("goal_pulse")
        if goal_pulse:
            scale = goal_pulse.get_scale()
            goal_size = int(CELL_SIZE * scale)
            goal_offset = (CELL_SIZE - goal_size) // 2
            goal_center_x = self.goal_x * CELL_SIZE + CELL_SIZE // 2
            goal_center_y = self.goal_y * CELL_SIZE + CELL_SIZE // 2 + MAZE_OFFSET_Y
            glow_radius = int(CELL_SIZE * scale * 1.5)
            glow_surface = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
            glow_color = (*theme["goal"][:3], 60)
            pygame.draw.circle(glow_surface, glow_color, (glow_radius, glow_radius), glow_radius)
            self.screen.blit(
                glow_surface,
                (goal_center_x - glow_radius, goal_center_y - glow_radius),
                special_flags=pygame.BLEND_ALPHA_SDL2,
            )
            goal_rect = pygame.Rect(
                self.goal_x * CELL_SIZE + goal_offset,
                self.goal_y * CELL_SIZE + goal_offset + MAZE_OFFSET_Y,
                goal_size,
                goal_size,
            )
            pygame.draw.rect(self.screen, theme["goal"], goal_rect)
            bright_color = tuple(min(255, c + 100) for c in theme["goal"][:3])
            pygame.draw.circle(
                self.screen, bright_color, (goal_center_x, goal_center_y), goal_size // 4
            )
            self.particle_system.create_goal_pulse(goal_center_x, goal_center_y, theme["goal"])
        else:
            goal_rect = pygame.Rect(
                self.goal_x * CELL_SIZE,
                self.goal_y * CELL_SIZE + MAZE_OFFSET_Y,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(self.screen, theme["goal"], goal_rect)

    def draw_hud(self):
        if not self.player:
            return
        if not self.game_won:
            elapsed_time = time.time() - self.start_time
        else:
            elapsed_time = self.time_taken
        hud_surface = pygame.Surface((SCREEN_WIDTH, HUD_HEIGHT), pygame.SRCALPHA)
        hud_surface.fill((0, 0, 0, 200))
        self.screen.blit(hud_surface, (0, 0))
        time_text = self.small_font.render(f"Time: {elapsed_time:.1f}s", True, WHITE)
        self.screen.blit(time_text, (10, 8))
        coins_text = self.small_font.render(
            f"Coins: {self.player.coins_collected}/{len(self.coins)}", True, GOLD
        )
        self.screen.blit(coins_text, (250, 8))
        score = self.player.coins_collected * 100
        score_text = self.small_font.render(f"Score: {score}", True, CYAN)
        self.screen.blit(score_text, (500, 8))
        theme_text = self.tiny_font.render(
            f"Theme: {self.selected_theme.title()}", True, LIGHT_BLUE
        )
        self.screen.blit(theme_text, (750, 12))

    def draw_win_screen(self):
        if not self.player:
            return
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        win_text = self.font.render("CONGRATULATIONS!", True, GOLD)
        win_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(win_text, win_rect)
        time_text = self.small_font.render(f"Time: {self.time_taken:.2f} seconds", True, WHITE)
        time_rect = time_text.get_rect(center=(SCREEN_WIDTH // 2, 220))
        self.screen.blit(time_text, time_rect)
        score = self.player.coins_collected * 100
        score_text = self.small_font.render(f"Score: {score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 260))
        self.screen.blit(score_text, score_rect)
        coins_text = self.small_font.render(
            f"Coins Collected: {self.player.coins_collected}/{len(self.coins)}", True, WHITE
        )
        coins_rect = coins_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
        self.screen.blit(coins_text, coins_rect)

        if self.entering_name:
            name_prompt = self.small_font.render("Enter your name:", True, LIGHT_BLUE)
            name_rect = name_prompt.get_rect(center=(SCREEN_WIDTH // 2, 360))
            self.screen.blit(name_prompt, name_rect)
            name_display = self.font.render(self.player_name + "_", True, YELLOW)
            name_display_rect = name_display.get_rect(center=(SCREEN_WIDTH // 2, 400))
            self.screen.blit(name_display, name_display_rect)
            instruction = self.small_font.render("Press ENTER to save | ESC to skip", True, GRAY)
            instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH // 2, 450))
            self.screen.blit(instruction, instruction_rect)
        else:
            restart_text = self.small_font.render(
                "Press R to play again | ESC to quit", True, LIGHT_BLUE
            )
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, 380))
            self.screen.blit(restart_text, restart_rect)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.game_state == "title":
                    action = self.title_screen.handle_input(event)
                    if action == "start_game":
                        self.reset_game()
                    elif action == "exit":
                        self.running = False
                    elif action and action.startswith("theme_changed:"):
                        self.selected_theme = action.split(":")[1]
                elif self.game_state == "playing":
                    if self.game_won and self.entering_name:
                        if event.key == pygame.K_RETURN:
                            if self.player and self.player_name.strip():
                                score = self.player.coins_collected * 100
                                self.db.save_score(
                                    self.player_name, score, self.time_taken
                                )
                            self.entering_name = False
                        elif event.key == pygame.K_ESCAPE:
                            self.entering_name = False
                        elif event.key == pygame.K_BACKSPACE:
                            self.player_name = self.player_name[:-1]
                        else:
                            if len(self.player_name) < 20 and event.unicode.isprintable():
                                self.player_name += event.unicode
                    elif self.game_won:
                        if event.key == pygame.K_r:
                            self.reset_game()
                        elif event.key == pygame.K_ESCAPE:
                            self.game_state = "title"
                    else:
                        if self.player:
                            moved = False
                            if event.key == pygame.K_UP or event.key == pygame.K_w:
                                moved = self.player.move(0, -1, self.maze)
                            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                                moved = self.player.move(0, 1, self.maze)
                            elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                                moved = self.player.move(-1, 0, self.maze)
                            elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                                moved = self.player.move(1, 0, self.maze)
                            elif event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                                self.game_state = "title"
                            elif event.key == pygame.K_F11:
                                pygame.display.toggle_fullscreen()
                            if moved:
                                player_x = self.player.x * CELL_SIZE + CELL_SIZE // 2
                                player_y = self.player.y * CELL_SIZE + CELL_SIZE // 2 + MAZE_OFFSET_Y
                                self.particle_system.create_trail(
                                    player_x, player_y, self.player.color
                                )

    def update(self):
        delta_time = self.clock.get_time() / 1000.0
        if self.game_state == "title":
            self.title_screen.update(delta_time)
        elif self.game_state == "playing" and not self.game_won:
            self.check_coin_collection()
            self.check_win_condition()
            for coin in self.coins:
                coin.update(delta_time)
        self.particle_system.update(delta_time)
        self.animation_manager.update(delta_time)

    def draw(self):
        self.screen.fill(BLACK)
        if self.game_state == "title":
            self.title_screen.draw(self.screen)
        elif self.game_state == "playing":
            self.draw_maze()
            self.particle_system.draw(self.screen)
            elapsed_time = time.time() - self.start_time if hasattr(self, "start_time") else 0
            for coin in self.coins:
                coin.draw(self.screen, elapsed_time)
            if self.player:
                self.player.draw(self.screen)
            if self.game_won:
                self.draw_win_screen()
            self.draw_hud()
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        self.db.close()
        pygame.quit()
        sys.exit()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
