"""
Title Screen and Menu System
Handles the main menu, settings, help screens with animations
"""

import pygame
import math

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
GOLD = (255, 215, 0)

THEMES = {
    'classic': {
        'wall': (64, 64, 64),
        'path': WHITE,
        'player': (0, 100, 255),
        'goal': (0, 255, 0),
        'coin': GOLD,
        'bg': BLACK
    },
    'dungeon': {
        'wall': (50, 40, 40),
        'path': (120, 110, 100),
        'player': (255, 0, 0),
        'goal': GOLD,
        'coin': (255, 255, 0),
        'bg': (20, 15, 15)
    },
    'space': {
        'wall': (10, 10, 30),
        'path': (30, 30, 60),
        'player': (0, 255, 255),
        'goal': (0, 255, 0),
        'coin': (255, 255, 0),
        'bg': (5, 5, 15)
    },
    'jungle': {
        'wall': (34, 139, 34),
        'path': (144, 238, 144),
        'player': (255, 165, 0),
        'goal': (255, 0, 0),
        'coin': GOLD,
        'bg': (0, 100, 0)
    }
}

class TitleScreen:
    """Title screen with animated menu"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.font = pygame.font.Font(None, 72)
        self.medium_font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 32)
        self.tiny_font = pygame.font.Font(None, 24)
        
        self.selected_menu_item = 0
        self.selected_theme = 'classic'
        self.animation_time = 0
        
        self.menu_items = ['Start Game', 'Options', 'Help', 'Settings', 'Exit']
        self.settings_items = list(THEMES.keys())
        
        self.state = 'main'
    
    def update(self, delta_time):
        """Update animations"""
        self.animation_time += delta_time
    
    def handle_input(self, event):
        """Handle keyboard input and return action"""
        if event.type != pygame.KEYDOWN:
            return None
        
        if self.state == 'main':
            if event.key == pygame.K_UP:
                self.selected_menu_item = (self.selected_menu_item - 1) % len(self.menu_items)
            elif event.key == pygame.K_DOWN:
                self.selected_menu_item = (self.selected_menu_item + 1) % len(self.menu_items)
            elif event.key == pygame.K_RETURN:
                if self.selected_menu_item == 0:
                    return 'start_game'
                elif self.selected_menu_item == 1:
                    self.state = 'options'
                elif self.selected_menu_item == 2:
                    self.state = 'help'
                elif self.selected_menu_item == 3:
                    self.state = 'settings'
                elif self.selected_menu_item == 4:
                    return 'exit'
        
        elif self.state == 'settings':
            if event.key == pygame.K_UP or event.key == pygame.K_LEFT:
                current_idx = self.settings_items.index(self.selected_theme)
                self.selected_theme = self.settings_items[(current_idx - 1) % len(self.settings_items)]
                return f'theme_changed:{self.selected_theme}'
            elif event.key == pygame.K_DOWN or event.key == pygame.K_RIGHT:
                current_idx = self.settings_items.index(self.selected_theme)
                self.selected_theme = self.settings_items[(current_idx + 1) % len(self.settings_items)]
                return f'theme_changed:{self.selected_theme}'
            elif event.key == pygame.K_ESCAPE:
                self.state = 'main'
        
        elif self.state in ['options', 'help']:
            if event.key == pygame.K_ESCAPE:
                self.state = 'main'
        
        return None
    
    def draw(self, screen):
        """Draw the appropriate screen"""
        if self.state == 'main':
            self._draw_main_menu(screen)
        elif self.state == 'settings':
            self._draw_settings(screen)
        elif self.state == 'help':
            self._draw_help(screen)
        elif self.state == 'options':
            self._draw_options(screen)
    
    def _draw_main_menu(self, screen):
        """Draw animated main menu"""
        theme = THEMES[self.selected_theme]
        screen.fill(theme['bg'])
        
        wave_offset = math.sin(self.animation_time * 2) * 20
        pulse = abs(math.sin(self.animation_time * 3)) * 0.3 + 0.7
        
        title_text = self.font.render("MAZE GAME", True, theme['goal'])
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 200 + wave_offset))
        screen.blit(title_text, title_rect)
        
        subtitle_text = self.small_font.render("AISSCE Computer Science Project", True, theme['player'])
        subtitle_rect = subtitle_text.get_rect(center=(self.screen_width // 2, 280))
        screen.blit(subtitle_text, subtitle_rect)
        
        for i, item in enumerate(self.menu_items):
            color = theme['coin'] if i == self.selected_menu_item else GRAY
            if i == self.selected_menu_item:
                scale = pulse
                font_size = int(48 * scale)
                item_font = pygame.font.Font(None, font_size)
            else:
                item_font = self.medium_font
            
            item_text = item_font.render(item, True, color)
            item_rect = item_text.get_rect(center=(self.screen_width // 2, 450 + i * 80))
            screen.blit(item_text, item_rect)
            
            if i == self.selected_menu_item:
                arrow_left = self.medium_font.render(">", True, color)
                arrow_right = self.medium_font.render("<", True, color)
                screen.blit(arrow_left, (item_rect.left - 60, item_rect.top))
                screen.blit(arrow_right, (item_rect.right + 30, item_rect.top))
        
        instructions = self.tiny_font.render("Use Arrow Keys to Navigate | Enter to Select", True, GRAY)
        inst_rect = instructions.get_rect(center=(self.screen_width // 2, self.screen_height - 50))
        screen.blit(instructions, inst_rect)
    
    def _draw_settings(self, screen):
        """Draw settings screen for theme selection"""
        theme = THEMES[self.selected_theme]
        screen.fill(theme['bg'])
        
        title_text = self.font.render("SETTINGS - THEMES", True, theme['player'])
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 150))
        screen.blit(title_text, title_rect)
        
        for i, theme_name in enumerate(self.settings_items):
            theme_colors = THEMES[theme_name]
            color = theme_colors['coin'] if theme_name == self.selected_theme else GRAY
            
            if theme_name == self.selected_theme:
                scale = abs(math.sin(self.animation_time * 3)) * 0.2 + 0.8
                font_size = int(52 * scale)
                item_font = pygame.font.Font(None, font_size)
            else:
                item_font = self.medium_font
            
            item_text = item_font.render(theme_name.upper(), True, color)
            item_rect = item_text.get_rect(center=(self.screen_width // 2, 350 + i * 100))
            screen.blit(item_text, item_rect)
            
            preview_rect = pygame.Rect(item_rect.right + 50, item_rect.top, 100, 50)
            pygame.draw.rect(screen, theme_colors['wall'], preview_rect)
            pygame.draw.rect(screen, theme_colors['player'], preview_rect.inflate(-20, -20))
            pygame.draw.circle(screen, theme_colors['coin'], preview_rect.center, 8)
            
            if theme_name == self.selected_theme:
                arrow_left = self.medium_font.render(">", True, color)
                arrow_right = self.medium_font.render("<", True, color)
                screen.blit(arrow_left, (item_rect.left - 60, item_rect.top))
                screen.blit(arrow_right, (preview_rect.right + 20, item_rect.top))
        
        back_text = self.small_font.render("Press ESC to Go Back", True, GRAY)
        back_rect = back_text.get_rect(center=(self.screen_width // 2, self.screen_height - 100))
        screen.blit(back_text, back_rect)
    
    def _draw_help(self, screen):
        """Draw help screen"""
        theme = THEMES[self.selected_theme]
        screen.fill(theme['bg'])
        
        title_text = self.font.render("HELP", True, theme['player'])
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 100))
        screen.blit(title_text, title_rect)
        
        help_lines = [
            "OBJECTIVE:",
            "Navigate from start (blue) to GOAL (green)",
            "Collect golden coins for bonus points!",
            "",
            "CONTROLS:",
            "Arrow Keys or W/A/S/D - Move player",
            "ESC - Pause/Return to menu",
            "",
            "SCORING:",
            "Each coin = 100 points",
            "Faster completion = Better ranking!",
            "",
            "TIPS:",
            "Remember your path to avoid dead ends",
            "Collect all coins for maximum score",
        ]
        
        y_offset = 250
        for line in help_lines:
            if line == "":
                y_offset += 20
                continue
            
            if line.endswith(":"):
                color = theme['coin']
                font = self.medium_font
            else:
                color = WHITE
                font = self.small_font
            
            text = font.render(line, True, color)
            text_rect = text.get_rect(center=(self.screen_width // 2, y_offset))
            screen.blit(text, text_rect)
            y_offset += 40
        
        back_text = self.small_font.render("Press ESC to Go Back", True, GRAY)
        back_rect = back_text.get_rect(center=(self.screen_width // 2, self.screen_height - 100))
        screen.blit(back_text, back_rect)
    
    def _draw_options(self, screen):
        """Draw options screen"""
        theme = THEMES[self.selected_theme]
        screen.fill(theme['bg'])
        
        title_text = self.font.render("OPTIONS", True, theme['player'])
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 200))
        screen.blit(title_text, title_rect)
        
        info_lines = [
            f"Current Theme: {self.selected_theme.upper()}",
            f"Screen Size: {self.screen_width}x{self.screen_height}",
            f"Maze Size: 45x25",
            f"FPS: 60",
        ]
        
        y_offset = 400
        for line in info_lines:
            text = self.medium_font.render(line, True, theme['coin'])
            text_rect = text.get_rect(center=(self.screen_width // 2, y_offset))
            screen.blit(text, text_rect)
            y_offset += 80
        
        back_text = self.small_font.render("Press ESC to Go Back", True, GRAY)
        back_rect = back_text.get_rect(center=(self.screen_width // 2, self.screen_height - 100))
        screen.blit(back_text, back_rect)
    
    def get_theme(self):
        """Get currently selected theme"""
        return self.selected_theme
    
    def set_theme(self, theme_name):
        """Set the theme"""
        if theme_name in THEMES:
            self.selected_theme = theme_name
