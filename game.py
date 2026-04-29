import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, SPEED,
    BLACK, WHITE, YELLOW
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
        except:
            try:
                self.font = pygame.font.SysFont('simsun', 35)
            except:
                self.font = pygame.font.Font(None, 35)
        
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.running = True

    def handle_events(self):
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
                
                if self.game_over and (event.key == pygame.K_r or event.key == pygame.K_R):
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
        self.screen.fill(BLACK)
        
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        self.show_score()
        
        if self.game_over:
            self.show_game_over()
        
        pygame.display.update()

    def show_score(self):
        text = self.font.render(f'分数: {self.score}', True, YELLOW)
        self.screen.blit(text, [10, 10])

    def show_game_over(self):
        game_over_text = self.font.render('游戏结束!', True, WHITE)
        restart_text = self.font.render('按 R 重新开始', True, WHITE)
        
        text_rect1 = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        text_rect2 = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        
        self.screen.blit(game_over_text, text_rect1)
        self.screen.blit(restart_text, text_rect2)

    def restart(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(SPEED)
        
        pygame.quit()
