import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE,
    EASY_SPEED, MEDIUM_SPEED, HARD_SPEED,
    BLACK, WHITE, RED, GREEN, DARK_GREEN,
    YELLOW, GRAY, LIGHT_GRAY, ORANGE, PURPLE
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
            self.font = pygame.font.SysFont('microsoftyahei', 35)
            self.small_font = pygame.font.SysFont('microsoftyahei', 28)
        except:
            try:
                self.font = pygame.font.SysFont('simsun', 35)
                self.small_font = pygame.font.SysFont('simsun', 28)
            except:
                self.font = pygame.font.Font(None, 35)
                self.small_font = pygame.font.Font(None, 28)
        
        self.snake = None
        self.food = None
        self.score = 0
        self.game_over = False
        self.running = True
        self.difficulty = None
        self.speed = MEDIUM_SPEED
        self.game_started = False

    def draw_grid(self):
        self.screen.fill(GRAY)
        for x in range(0, SCREEN_WIDTH, BLOCK_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (x, 0), (x, SCREEN_HEIGHT), 1)
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (0, y), (SCREEN_WIDTH, y), 1)

    def show_difficulty_menu(self):
        self.draw_grid()
        
        title = self.font.render('选择难度', True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120))
        self.screen.blit(title, title_rect)
        
        easy_text = self.small_font.render('1. 简单模式 (慢速)', True, GREEN)
        easy_rect = easy_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(easy_text, easy_rect)
        
        medium_text = self.small_font.render('2. 中等模式 (推荐)', True, ORANGE)
        medium_rect = medium_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10))
        self.screen.blit(medium_text, medium_rect)
        
        hard_text = self.small_font.render('3. 困难模式 (快速)', True, RED)
        hard_rect = hard_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(hard_text, hard_rect)
        
        hint_text = self.small_font.render('按数字键 1-3 或 方向键选择，回车键确认', True, WHITE)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 130))
        self.screen.blit(hint_text, hint_rect)
        
        pygame.display.update()

    def handle_difficulty_selection(self):
        selected = 1
        
        while self.running and not self.game_started:
            self.show_difficulty_menu()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    return
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        self.speed = EASY_SPEED
                        self.difficulty = '简单'
                        self.game_started = True
                    elif event.key == pygame.K_2:
                        self.speed = MEDIUM_SPEED
                        self.difficulty = '中等'
                        self.game_started = True
                    elif event.key == pygame.K_3:
                        self.speed = HARD_SPEED
                        self.difficulty = '困难'
                        self.game_started = True
                    elif event.key == pygame.K_UP:
                        selected = 1 if selected <= 1 else selected - 1
                    elif event.key == pygame.K_DOWN:
                        selected = 3 if selected >= 3 else selected + 1
                    elif event.key == pygame.K_RETURN:
                        if selected == 1:
                            self.speed = EASY_SPEED
                            self.difficulty = '简单'
                        elif selected == 2:
                            self.speed = MEDIUM_SPEED
                            self.difficulty = '中等'
                        elif selected == 3:
                            self.speed = HARD_SPEED
                            self.difficulty = '困难'
                        self.game_started = True
            
            self.clock.tick(30)
        
        if self.game_started:
            self.snake = Snake()
            self.food = Food()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if not self.game_over:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction('UP')
                    if event.key == pygame.K_DOWN:
                        self.snake.change_direction('DOWN')
                    if event.key == pygame.K_LEFT:
                        self.snake.change_direction('LEFT')
                    if event.key == pygame.K_RIGHT:
                        self.snake.change_direction('RIGHT')
                
                if self.game_over:
                    if event.key == pygame.K_r or event.unicode.lower() == 'r':
                        self.restart()

    def update(self):
        if self.game_over:
            return
        
        self.snake.move()
        
        head = self.snake.get_head()
        
        if head[0] < 0 or head[0] >= SCREEN_WIDTH or head[1] < 0 or head[1] >= SCREEN_HEIGHT:
            self.game_over = True
        
        if self.snake.check_self_collision():
            self.game_over = True
        
        food_pos = self.food.get_position()
        if head[0] == food_pos[0] and head[1] == food_pos[1]:
            self.score += 1
            self.food.spawn(self.snake.get_body())
        else:
            self.snake.shrink()

    def draw(self):
        self.draw_grid()
        
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        self.show_score()
        
        if self.game_over:
            self.show_game_over()
        
        pygame.display.update()

    def show_score(self):
        score_text = self.font.render(f'分数: {self.score}', True, YELLOW)
        self.screen.blit(score_text, [10, 10])
        
        diff_text = self.small_font.render(f'难度: {self.difficulty}', True, ORANGE)
        self.screen.blit(diff_text, [10, 50])

    def show_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render('游戏结束!', True, RED)
        score_text = self.font.render(f'最终分数: {self.score}', True, YELLOW)
        restart_text = self.small_font.render('按 R 重新开始', True, WHITE)
        exit_text = self.small_font.render('按 ESC 退出', True, LIGHT_GRAY)
        
        text_rect1 = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        text_rect2 = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        text_rect3 = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        text_rect4 = exit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        
        self.screen.blit(game_over_text, text_rect1)
        self.screen.blit(score_text, text_rect2)
        self.screen.blit(restart_text, text_rect3)
        self.screen.blit(exit_text, text_rect4)

    def restart(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def run(self):
        self.handle_difficulty_selection()
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.speed)
        
        pygame.quit()
