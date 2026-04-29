import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, DIFFICULTIES,
    BLACK, WHITE, YELLOW, DARK_GRAY, LIGHT_GRAY, GREEN, RED, ORANGE, CYAN
)
from snake import Snake
from food import Food


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('贪吃蛇游戏')
        self.clock = pygame.time.Clock()
        
        try:
            self.font_large = pygame.font.SysFont('microsoftyahei', 60)
            self.font_medium = pygame.font.SysFont('microsoftyahei', 40)
            self.font_small = pygame.font.SysFont('microsoftyahei', 28)
        except:
            try:
                self.font_large = pygame.font.SysFont('simsun', 60)
                self.font_medium = pygame.font.SysFont('simsun', 40)
                self.font_small = pygame.font.SysFont('simsun', 28)
            except:
                self.font_large = pygame.font.Font(None, 60)
                self.font_medium = pygame.font.Font(None, 40)
                self.font_small = pygame.font.Font(None, 28)
        
        self.difficulty = 'normal'
        self.game_state = 'menu'
        self.selected_menu = 0
        self.menu_items = ['开始游戏', '选择难度', '退出游戏']
        self.difficulty_items = ['简单', '中等', '困难', '返回']
        self.selected_difficulty = 1
        
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.running = True

    def get_speed(self):
        return DIFFICULTIES[self.difficulty]['speed']

    def draw_background(self):
        self.screen.fill(DARK_GRAY)
        for x in range(0, SCREEN_WIDTH, BLOCK_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (x, 0), (x, SCREEN_HEIGHT), 1)
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (0, y), (SCREEN_WIDTH, y), 1)

    def draw_text(self, text, font, color, x, y, center=False):
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
            self.screen.blit(text_surface, text_rect)
        else:
            self.screen.blit(text_surface, (x, y))

    def draw_button(self, text, x, y, width, height, color, hover_color, is_selected=False):
        mouse = pygame.mouse.get_pos()
        button_rect = pygame.Rect(x, y, width, height)
        
        if button_rect.collidepoint(mouse) or is_selected:
            pygame.draw.rect(self.screen, hover_color, button_rect)
            pygame.draw.rect(self.screen, WHITE, button_rect, 3)
        else:
            pygame.draw.rect(self.screen, color, button_rect)
            pygame.draw.rect(self.screen, LIGHT_GRAY, button_rect, 2)
        
        self.draw_text(text, self.font_small, WHITE, x + width // 2, y + height // 2, center=True)
        return button_rect

    def handle_menu_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_menu = (self.selected_menu - 1) % len(self.menu_items)
                if event.key == pygame.K_DOWN:
                    self.selected_menu = (self.selected_menu + 1) % len(self.menu_items)
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    self.execute_menu_action()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                button_y = 250
                for i, item in enumerate(self.menu_items):
                    button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, button_y, 200, 60)
                    if button_rect.collidepoint(mouse):
                        self.selected_menu = i
                        self.execute_menu_action()
                        break
                    button_y += 80

    def execute_menu_action(self):
        if self.selected_menu == 0:
            self.start_game()
        elif self.selected_menu == 1:
            self.game_state = 'difficulty'
        elif self.selected_menu == 2:
            self.running = False

    def handle_difficulty_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_difficulty = (self.selected_difficulty - 1) % len(self.difficulty_items)
                if event.key == pygame.K_DOWN:
                    self.selected_difficulty = (self.selected_difficulty + 1) % len(self.difficulty_items)
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    self.execute_difficulty_action()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                button_y = 200
                for i, item in enumerate(self.difficulty_items):
                    button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, button_y, 200, 60)
                    if button_rect.collidepoint(mouse):
                        self.selected_difficulty = i
                        self.execute_difficulty_action()
                        break
                    button_y += 80

    def execute_difficulty_action(self):
        if self.selected_difficulty == 0:
            self.difficulty = 'easy'
            self.game_state = 'menu'
        elif self.selected_difficulty == 1:
            self.difficulty = 'normal'
            self.game_state = 'menu'
        elif self.selected_difficulty == 2:
            self.difficulty = 'hard'
            self.game_state = 'menu'
        elif self.selected_difficulty == 3:
            self.game_state = 'menu'

    def handle_game_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.change_direction('UP')
                if event.key == pygame.K_DOWN:
                    self.snake.change_direction('DOWN')
                if event.key == pygame.K_LEFT:
                    self.snake.change_direction('LEFT')
                if event.key == pygame.K_RIGHT:
                    self.snake.change_direction('RIGHT')
                if event.key == pygame.K_ESCAPE:
                    self.game_state = 'paused'
                
                if self.game_over:
                    if event.unicode and event.unicode.lower() == 'r':
                        self.restart()
                    elif event.unicode and event.unicode.lower() == 'm':
                        self.game_state = 'menu'
                        self.game_over = False

    def handle_pause_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_SPACE:
                    self.game_state = 'playing'
                if event.key == pygame.K_m:
                    self.game_state = 'menu'
                    self.game_over = False

    def start_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.game_state = 'playing'

    def update(self):
        if self.game_over or self.game_state != 'playing':
            return
        
        self.snake.move()
        
        head = self.snake.get_head()
        
        if head[0] < 0 or head[0] >= SCREEN_WIDTH or head[1] < 0 or head[1] >= SCREEN_HEIGHT:
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
        
        if self.snake.check_self_collision():
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
        
        food_pos = self.food.get_position()
        if head[0] == food_pos[0] and head[1] == food_pos[1]:
            self.score += 1
            self.food.spawn(self.snake.get_body())
        else:
            self.snake.shrink()

    def draw_menu(self):
        self.screen.fill(DARK_GRAY)
        
        self.draw_text('贪吃蛇游戏', self.font_large, GREEN, SCREEN_WIDTH // 2, 100, center=True)
        self.draw_text('使用方向键控制，ESC暂停', self.font_small, YELLOW, SCREEN_WIDTH // 2, 170, center=True)
        
        button_y = 250
        for i, item in enumerate(self.menu_items):
            self.draw_button(item, SCREEN_WIDTH // 2 - 100, button_y, 200, 60, 
                            LIGHT_GRAY, ORANGE, is_selected=(i == self.selected_menu))
            button_y += 80
        
        self.draw_text(f'当前难度: {DIFFICULTIES[self.difficulty]["name"]}', self.font_small, CYAN, 
                       SCREEN_WIDTH // 2, 520, center=True)
        
        if self.high_score > 0:
            self.draw_text(f'最高分: {self.high_score}', self.font_small, YELLOW,
                          SCREEN_WIDTH // 2, 560, center=True)
        
        pygame.display.update()

    def draw_difficulty_menu(self):
        self.screen.fill(DARK_GRAY)
        
        self.draw_text('选择难度', self.font_large, GREEN, SCREEN_WIDTH // 2, 100, center=True)
        
        button_y = 200
        for i, item in enumerate(self.difficulty_items):
            is_current = False
            if i == 0 and self.difficulty == 'easy':
                is_current = True
            elif i == 1 and self.difficulty == 'normal':
                is_current = True
            elif i == 2 and self.difficulty == 'hard':
                is_current = True
            
            self.draw_button(item + (' (当前)' if is_current else ''), 
                            SCREEN_WIDTH // 2 - 100, button_y, 200, 60, 
                            LIGHT_GRAY, ORANGE, is_selected=(i == self.selected_difficulty))
            button_y += 80
        
        pygame.display.update()

    def draw_game(self):
        self.draw_background()
        
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        self.show_score()
        
        if self.game_over:
            self.show_game_over()
        
        if self.game_state == 'paused':
            self.show_pause()
        
        pygame.display.update()

    def show_score(self):
        score_text = self.font_small.render(f'分数: {self.score}', True, YELLOW)
        self.screen.blit(score_text, [10, 10])
        
        high_score_text = self.font_small.render(f'最高分: {self.high_score}', True, CYAN)
        self.screen.blit(high_score_text, [10, 45])
        
        difficulty_text = self.font_small.render(f'难度: {DIFFICULTIES[self.difficulty]["name"]}', True, ORANGE)
        self.screen.blit(difficulty_text, [SCREEN_WIDTH - 150, 10])

    def show_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text('游戏结束!', self.font_large, RED, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80, center=True)
        self.draw_text(f'最终分数: {self.score}', self.font_medium, YELLOW, 
                       SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, center=True)
        self.draw_text('按 R 重新开始 | 按 M 返回菜单', self.font_small, WHITE, 
                       SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60, center=True)

    def show_pause(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text('游戏暂停', self.font_large, CYAN, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40, center=True)
        self.draw_text('按 ESC 或 空格 继续 | 按 M 返回菜单', self.font_small, WHITE, 
                       SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20, center=True)

    def restart(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def run(self):
        while self.running:
            if self.game_state == 'menu':
                self.handle_menu_events()
                self.draw_menu()
                self.clock.tick(30)
            
            elif self.game_state == 'difficulty':
                self.handle_difficulty_events()
                self.draw_difficulty_menu()
                self.clock.tick(30)
            
            elif self.game_state == 'playing':
                self.handle_game_events()
                self.update()
                self.draw_game()
                self.clock.tick(self.get_speed())
            
            elif self.game_state == 'paused':
                self.handle_pause_events()
                self.draw_game()
                self.clock.tick(30)
        
        pygame.quit()
